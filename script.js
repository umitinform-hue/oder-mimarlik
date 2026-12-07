const tx=(s,t)=>{let r=s;try{const l=document.documentElement.lang==='sr-ME'?'me':document.documentElement.lang;const d=(window.ODER_I18N||{})[l];if(d&&d[s])r=d[s]}catch{}return t===undefined?r:r.replace('{t}',t)};
const CONTACT_EMAIL = "info@odergroup.com.tr";
// Öder Mimarlık Proje Talebi — Formspree endpoint.
const FORM_ENDPOINT = "https://formsubmit.co/ajax/info@odergroup.com.tr";
const scriptElement=[...document.scripts].find((script)=>script.src.includes("/script.js"));
const siteRoot=scriptElement?new URL("./",scriptElement.src):new URL("./",location.href);
const assetUrl=(path)=>new URL(path,siteRoot).pathname;
document.querySelector('#year').textContent=new Date().getFullYear();

// Keep language selection on this page; no third-party translation redirect.
const langButton=document.querySelector('.lang-button');
langButton.addEventListener('click',()=>document.querySelector('.lang-menu').classList.toggle('open'));
document.addEventListener('click',e=>{if(!e.target.closest('.lang-wrap'))document.querySelector('.lang-menu').classList.remove('open')});
const languageNames={tr:'TR',en:'EN',bg:'BG',ro:'RO',sr:'SR',sq:'SQ'};
const translatedCopy={
  tr:{heroTitle:'Mobilya iyi,<br>mekân bambaşka<span class="dot">.</span>',heroLead:'Ölçüye özel mobilya, mutfak ve iç mekân tasarımıyla yaşam ve çalışma alanlarınızı fikirden uygulamaya taşıyoruz.',heroCta:'Proje fikrini paylaş <span>↗</span>',heroExplore:'Uygulama ve tasarımlar <span>↓</span>'},
  en:{heroTitle:'Furniture that transforms<br>a room<span class="dot">.</span>',heroLead:'We bring living and working spaces from idea to completion with bespoke furniture, kitchens and interior design.',heroCta:'Share your project <span>↗</span>',heroExplore:'Explore our work <span>↓</span>'}
};
function setLanguage(lang){
  const copy=translatedCopy[lang];document.querySelector('.lang-menu').classList.remove('open');
  if(!copy){document.documentElement.lang='tr';langButton.innerHTML='TR <span>⌄</span>';document.querySelector('.language-help').textContent='Bu dilin tam sayfa çevirisi henüz hazır değil. Site Türkçe kalır; çeviri dış sayfada açılmaz.';try{localStorage.removeItem('oder-language')}catch{};return}
  document.documentElement.lang=lang;document.querySelectorAll('[data-i18n]').forEach(el=>{if(copy[el.dataset.i18n])el.innerHTML=copy[el.dataset.i18n]});
  document.querySelector('.language-help').textContent=lang==='en'?'English project introduction selected. For a complete scope, share your project and we will reply in English.':'Türkçe içerik seçildi.';
  langButton.innerHTML=`${languageNames[lang]||lang.toUpperCase()} <span>⌄</span>`;try{localStorage.setItem('oder-language',lang)}catch{}
}document.querySelectorAll('[data-translate]').forEach(button=>button.addEventListener('click',()=>{track('language_select',{language:button.dataset.translate});setLanguage(button.dataset.translate);window.dispatchEvent(new CustomEvent('oder:language',{detail:button.dataset.translate}))}));
window.dataLayer=window.dataLayer||[];
function track(name, detail={}){const eventName=`oder_${name}`;window.dataLayer.push({event:eventName,...detail});if(typeof window.gtag==='function')window.gtag('event',eventName,detail);window.dispatchEvent(new CustomEvent(`oder:${name}`,{detail}))}
document.querySelectorAll('a[href^="tel:"],a[href*="wa.me"],a[href^="mailto:"]').forEach(a=>a.addEventListener('click',()=>track(a.href.includes('wa.me')?'whatsapp_click':a.href.startsWith('tel:')?'phone_click':'email_click',{href:a.href})));
document.querySelectorAll('.service-card,.hero-actions a,.estimate-action').forEach(a=>a.addEventListener('click',()=>track('cta_click',{text:a.textContent.trim()})));document.querySelectorAll('.hero-actions .button').forEach(a=>a.addEventListener('click',()=>track('hero_cta_click',{text:a.textContent.trim()})));document.querySelectorAll('#portfolio-gallery a').forEach(a=>a.addEventListener('click',()=>track('project_gallery_open',{href:a.href})));

if(document.documentElement.lang==='tr'){try{const saved=localStorage.getItem('oder-language');if(saved&&languageNames[saved])setLanguage(saved)}catch{}}
if(window.matchMedia?.('(prefers-reduced-motion: reduce)').matches||navigator.connection?.saveData){document.querySelectorAll('video[autoplay]').forEach(video=>{video.pause();video.autoplay=false;video.removeAttribute('autoplay')})}

const menuToggle=document.querySelector('.menu-toggle');
menuToggle.addEventListener('click',()=>{const nav=document.querySelector('.nav');const open=nav.classList.toggle('open');menuToggle.setAttribute('aria-expanded',String(open));menuToggle.setAttribute('aria-label',open?tx('Menüyü kapat'):tx('Menüyü aç'))});
document.querySelectorAll('.nav a').forEach(link=>link.addEventListener('click',()=>{document.querySelector('.nav').classList.remove('open');menuToggle.setAttribute('aria-expanded','false')}));

// Build a lazy-loaded gallery from the user's supplied, deduplicated field-photo set.
const gallery=document.querySelector('#portfolio-gallery');
if(gallery&&Array.isArray(window.ODER_PORTFOLIO_PHOTOS)){
  const descriptions=['Fuar veya showroom alanı · ürün sunumu ve dolaşım','Showroom girişi · karşılama ve marka görünürlüğü','Sergileme alanı · ürünleri öne çıkaran düzen','Salon · TV duvarı, raflar ve depolama','Giriş alanı · duvar boyunca depolama','Özel mobilya · kapak ve raf düzeni','Dolap içi · depolama yerleşimi','Vestiyer · girişte düzenli saklama','Gardırop · tavana kadar depolama','Oturma alanı · TV ünitesi ve şömine çevresi','Salon · medya duvarı ve mobilya','Mutfak · dolap ve tezgâh ilişkisi','Mutfak · cam kapaklı üst modüller','Mutfak · modüler dolap ve depolama','Mutfak · açık raf ve tezgâh','Mutfak · dolap kapak ve donanım detayı','İç kapı · yüzey ve doğrama detayı','Salon · TV ünitesi ve duvar paneli','Banyo · duş kabini ve cam bölme','Banyo · duş alanı cam uygulaması','Banyo · duş kabini detayları','İç mekân · renkli panel/kapı yüzeyi','Mutfak · tezgâh ve dolap çözümü','Dolap · dikey depolama alanı','Kapı ve geçiş alanı','Radyatör çevresi · niş ve kullanım alanı','Çalışma alanı · masa duvarı ve raflar','Çalışma odası · duvar rengi ve masa yerleşimi','Çalışma alanı · duvar ve depolama','Ev ofisi · masa ve raf düzeni','Duvar paneli · yatay yüzey düzeni','Çalışma alanı · kompakt masa çözümü','Çocuk/çalışma odası · duvar ve masa','Giriş · kapı çevresi ve duvar kaplaması','Duvar ünitesi · gömme depolama','İç mekân · özel ölçü mobilya','Koridor · duvar boyunca depolama','Koridor · raf ve dolaşım ilişkisi','Hol · gömme dolap ve geçiş alanı','Koridor · uzun duvar yüzeyleri','Hol · depolama ve aydınlatma','Giriş alanı · kapaklı depolama','Koridor · raflı sergileme','Perakende · raf ve ürün sergileme','Mağaza · duvar tipi teşhir rafı','Perakende · dikey ürün sergileme','Mağaza · raf sistemi detayı','Showroom · ürün teşhir duvarı','Cam bölme · iç mekân ayırıcı','Mutfak · genel dolap ve tezgâh görünümü','Gardırop · kapaklı depolama','Giyinme alanı · raf düzeni','Gardırop · askı ve raf yerleşimi','Giyinme alanı · dolap içi düzen','Dolap · raf ve askı sistemi','Oturma odası · TV alanı ve depolama','Salon · medya ünitesi ve duvar yüzeyi','Oturma alanı · mobilya ve TV duvarı','Sergileme · raflı niş düzeni','Saha arşivi · mekân kaydı','3D tasarım görünümü · showroom mobilyası','3D tasarım görünümü · teşhir sistemi','3D tasarım görünümü · mağaza rafları','3D plan/görünüş · ürün yerleşimi','3D tasarım görünümü · camlı sergileme'];
  const gd=d=>d.split(' · ').map(x=>tx(x)).join(' · ');
  for(const [index,photo] of window.ODER_PORTFOLIO_PHOTOS.entries()){const figure=document.createElement('figure');const link=document.createElement('a');link.href=assetUrl(`assets/portfolio/${photo.original}`);link.target='_blank';link.rel='noopener';link.setAttribute('aria-label',tx('{t} — orijinal fotoğrafı yeni sekmede aç',gd(descriptions[index]||'Saha görseli')));const img=document.createElement('img');img.src=assetUrl(`assets/portfolio/${photo.file}`);img.alt=gd(descriptions[index]||'Saha arşivinden iç mekân görseli');img.loading='lazy';img.width=photo.width;img.height=photo.height;const caption=document.createElement('figcaption');caption.textContent=gd(descriptions[index]||'Saha arşivinden iç mekân görseli');link.append(img);figure.append(link,caption);gallery.append(figure)}
}

// Design laboratory: a private, locally generated concept board, not an AI room render.
const roomInput=document.querySelector('#room-photo'),roomPreview=document.querySelector('#room-photo-preview'),drop=document.querySelector('#photo-drop');
let roomImage=null,roomObjectUrl='',activeStyle='warm';
const stylePresets={warm:{label:'Doğal & sıcak',colors:['#c9a77b','#e9dfce','#59604b'],title:'Doğal dokularla sıcak bir başlangıç',copy:'Açık ahşap, dokulu kumaş ve yumuşak kontrastları birlikte değerlendirin.'},modern:{label:'Modern çizgiler',colors:['#b6aaa0','#353a3d','#d8cdb9'],title:'Net çizgiler, dengeli kontrast',copy:'Sade formlar, düzenli depolama ve seçilmiş vurgu yüzeyleriyle ilerleyin.'},minimal:{label:'Sade & ferah',colors:['#f0eee7','#c9c6bb','#aeb8ad'],title:'Ferah hissettiren yalınlık',copy:'Açık tonlar, görsel kalabalığı azaltan depolama ve doğal ışık öncelikli olsun.'},bold:{label:'Renkli karakter',colors:['#d86b4c','#e2b94f','#354f54'],title:'Renkle kişilik kazanan mekân',copy:'Bir ana vurgu rengi seçip mobilya ve aksesuarlarla kontrollü biçimde tekrarlayın.'}};
document.querySelectorAll('.style-choice').forEach(button=>button.addEventListener('click',()=>{document.querySelector('.style-choice.selected')?.classList.remove('selected');button.classList.add('selected');activeStyle=button.dataset.style}));
roomInput?.addEventListener('change',()=>{const file=roomInput.files?.[0];if(!file)return;if(!file.type.startsWith('image/')){document.querySelector('#design-status').textContent='Lütfen JPG, PNG veya WebP türünde bir fotoğraf seçin.';roomInput.value='';return}if(file.size>12*1024*1024){document.querySelector('#design-status').textContent='Fotoğraf 12 MB sınırını aşıyor. Daha küçük bir dosya seçin.';roomInput.value='';return}if(roomObjectUrl)URL.revokeObjectURL(roomObjectUrl);roomObjectUrl=URL.createObjectURL(file);roomPreview.src=roomObjectUrl;roomPreview.hidden=false;drop?.classList.add('has-photo');roomImage=new Image();roomImage.src=roomObjectUrl;document.querySelector('#design-status').textContent='Fotoğraf bu cihazda görüntüleniyor; dosya sunucuya yüklenmez.'});
document.querySelector('#generate-concept')?.addEventListener('click',()=>{if(!roomImage){document.querySelector('#design-status').textContent='Önce bir oda fotoğrafı seçin.';roomInput.focus();return}if(!roomImage.complete||!roomImage.naturalWidth){document.querySelector('#design-status').textContent='Fotoğraf hazırlanıyor. Birkaç saniye sonra yeniden deneyin.';return}const preset=stylePresets[activeStyle],room=document.querySelector('#room-type').value,notes=document.querySelector('#room-notes').value.trim();document.querySelector('#concept-image').src=roomObjectUrl;document.querySelector('#concept-style-tag').textContent=preset.label;document.querySelector('#concept-heading').textContent=`${room}: ${preset.title}`;document.querySelector('#concept-description').textContent=preset.copy;const palette=document.querySelector('#concept-palette');palette.replaceChildren(...preset.colors.map(color=>{const chip=document.createElement('span');chip.style.background=color;chip.title=color;chip.setAttribute('aria-label',`Renk ${color}`);return chip}));document.querySelector('#concept-recommendation').textContent=notes?`Notunuz: ${notes}. Bu isteği malzeme, ölçü ve mobilya planı görüşmesinde ele alabiliriz.`:'Sonraki adım: ölçüleri ve mevcut mobilyaları not ederek bu stil yönünü detaylandırın.';document.querySelector('#concept-result').hidden=false;document.querySelector('#concept-result').scrollIntoView({behavior:'smooth',block:'center'});document.querySelector('#design-status').textContent='Konsept panonuz hazır. Fotoğraf yalnızca bu tarayıcı oturumunda kullanılıyor.'});
document.querySelector('#download-concept')?.addEventListener('click',()=>{if(!roomImage)return;const canvas=document.createElement('canvas');canvas.width=1400;canvas.height=900;const ctx=canvas.getContext('2d'),preset=stylePresets[activeStyle];ctx.fillStyle='#f5f1e8';ctx.fillRect(0,0,1400,900);const scale=Math.max(700/roomImage.width,820/roomImage.height),w=roomImage.width*scale,h=roomImage.height*scale;ctx.save();ctx.beginPath();ctx.roundRect(40,40,700,820,20);ctx.clip();ctx.drawImage(roomImage,40+(700-w)/2,40+(820-h)/2,w,h);ctx.restore();ctx.fillStyle='#242821';ctx.font='700 20px Arial';ctx.fillText('ÖDER · KİŞİSEL TASARIM PANOSU',790,110);ctx.font='700 42px Arial';ctx.fillText(document.querySelector('#room-type').value,790,180);ctx.font='600 28px Arial';ctx.fillText(preset.label,790,245);ctx.font='22px Arial';wrapCanvasText(ctx,preset.copy,790,310,540,36);preset.colors.forEach((color,i)=>{ctx.fillStyle=color;ctx.beginPath();ctx.roundRect(790+i*145,450,115,115,14);ctx.fill()});ctx.fillStyle='#333';ctx.font='18px Arial';wrapCanvasText(ctx,document.querySelector('#room-notes').value||'Konsept yönü: ölçü, malzeme ve kullanım ihtiyacına göre detaylandırılır.',790,620,535,30);ctx.fillStyle='#74766e';ctx.font='15px Arial';ctx.fillText('İlham panosu · ölçülü uygulama projesi değildir',790,810);canvas.toBlob(blob=>{if(!blob)return;const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='oder-kisisel-tasarim-panosu.png';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)},'image/png')});
function wrapCanvasText(ctx,text,x,y,maxWidth,lineHeight){let line='';for(const word of text.split(' ')){const test=line?`${line} ${word}`:word;if(ctx.measureText(test).width>maxWidth&&line){ctx.fillText(line,x,y);line=word;y+=lineHeight}else line=test}if(line)ctx.fillText(line,x,y)}

const conceptGallery=document.querySelector('#concept-gallery');
if(conceptGallery){const concepts=[['mustafa-01-clean.jpg','Mutfak mobilyası','Dolap modülleri, açık raf ve tezgâh ilişkisi üzerine 3D tasarım çalışması.'],['mustafa-02-clean.jpg','Çağdaş mutfak düzeni','Depolama ve çalışma yüzeylerini birlikte ele alan mutfak konsepti.'],['mustafa-03-clean.jpg','Açık tonlu mutfak','Aydınlık yüzeyler ve sade kapak çizgileriyle tasarım fikri.'],['mustafa-05-clean.jpg','Mermer etkili TV duvarı','Salon mobilyası, dekoratif yüzey ve sergileme nişleri için 3D fikir.'],['mustafa-06-clean.jpg','Özel sergileme nişleri','Aydınlatmalı raf ve vitrin detayları üzerine mobilya konsepti.'],['mustafa-07-clean.jpg','Salon ve oturma alanı','TV duvarı ve oturma grubu çevresindeki yerleşim fikri.']];for(const [file,t0,c0] of concepts){const title=tx(t0),copy=tx(c0);const card=document.createElement('figure'),link=document.createElement('a'),img=document.createElement('img'),caption=document.createElement('figcaption');link.href=assetUrl(`assets/design-inspiration/mustafa/${file}`);link.target='_blank';link.rel='noopener';link.setAttribute('aria-label',tx('{t}, orijinal görseli yeni sekmede aç',title));img.src=assetUrl(`assets/design-inspiration/mustafa/${file}`);img.alt=tx('3D tasarım konsepti: {t}',title);img.loading='lazy';caption.innerHTML=`<b>${title}</b><span>${copy}</span>`;link.append(img);card.append(link,caption);conceptGallery.append(card)}}
const videoGallery=document.querySelector('#video-gallery');if(videoGallery&&Array.isArray(window.ODER_VIDEOS))for(const video of window.ODER_VIDEOS){const card=document.createElement('article'),player=document.createElement('video'),source=document.createElement('source'),title=document.createElement('h3'),desc=document.createElement('p');card.className='video-card';player.controls=true;player.playsInline=true;player.preload='metadata';player.muted=true;player.defaultMuted=true;player.setAttribute('muted','');player.setAttribute('aria-label',tx(video.title));if(video.poster)player.poster=assetUrl(`assets/videos/${video.poster}`);source.src=assetUrl(`assets/videos/${video.file}`);source.type='video/mp4';player.append(source);title.textContent=tx(video.title);desc.textContent=tx(video.description);card.append(player,title,desc);videoGallery.append(card)}

document.querySelectorAll('[data-b2b-cta]').forEach(link=>link.addEventListener('click',()=>{const message=document.querySelector('[name="message"]');if(message)message.value='Kurumsal mobilya tasarımı / perakende teklif görüşmesi talebi. Marka veya kategori: ____. Ürün / mağaza kapsamı: ____. Tahmini adet ve teslimat bölgesi: ____.'}));

// Project estimate from the user-provided EUR/m² rates, quality tiers and country multipliers.
const PRICE_CONFIG=window.ODER_PRICING;
window.calculateProjectEstimate=function(areaM2,category,quality,countryCode){
  const area=Number(areaM2);
  const baseRate=PRICE_CONFIG.basePriceEUR[category];
  const qualityFactor=PRICE_CONFIG.qualityMultiplier[quality];
  const regionFactor=PRICE_CONFIG.countryMultiplier[countryCode];
  if(!Number.isFinite(area)||area<=0||!baseRate||!qualityFactor||!regionFactor){
    throw new RangeError('Geçerli alan, kategori, kalite ve desteklenen ülke kodu girilmelidir.');
  }
  let total=area*baseRate*qualityFactor*regionFactor;
  const consultancyBonus=category==='extreme'&&area>PRICE_CONFIG.extremeConsultancyAreaThreshold;
  if(consultancyBonus) total*=PRICE_CONFIG.extremeConsultancyMultiplier;
  return {total,minimum:total*(1-PRICE_CONFIG.rangeMargin),maximum:total*(1+PRICE_CONFIG.rangeMargin),currency:'EUR',consultancyBonus,area,category,quality,countryCode};
};
if(document.querySelector('#calc-area')){
const area=document.querySelector('#calc-area'),areaOutput=document.querySelector('#area-output'),country=document.querySelector('#calc-country');
let projectType='kitchen';let projectTypeLabel='Mutfak dolabı & mutfak';
const selectedSegment=()=>document.querySelector('input[name="segment"]:checked').value;
function formatEuro(value){return `${new Intl.NumberFormat('tr-TR',{maximumFractionDigits:0}).format(value)} €`}
function updateEstimate(){
  areaOutput.value=`${area.value} m²`;areaOutput.textContent=areaOutput.value;
  const estimate=window.calculateProjectEstimate(area.value,projectType,selectedSegment(),country.value);
  const price=document.querySelector('#estimate-price'),time=document.querySelector('#estimate-time');
  price.textContent=`${formatEuro(estimate.minimum)} - ${formatEuro(estimate.maximum)}`;
  time.textContent=estimate.consultancyBonus?tx('100 m² üzeri ekstrem proje için %10 mimarlık danışmanlık payı dahil.'):tx('Yaklaşık hesap · Kesin kapsam ve teslimat süresi keşif sonrası netleştirilir.');
}
area.addEventListener('input',updateEstimate);country.addEventListener('change',()=>{track('country_select',{country:country.value});updateEstimate()});
document.querySelectorAll('input[name="segment"]').forEach(input=>input.addEventListener('change',updateEstimate));
document.querySelectorAll('.type-option').forEach(button=>button.addEventListener('click',()=>{document.querySelector('.type-option.active')?.classList.remove('active');button.classList.add('active');projectType=button.dataset.type;projectTypeLabel=button.textContent.trim();updateEstimate()}));
updateEstimate();
document.querySelector('#use-estimate').addEventListener('click',()=>{track('calculator_complete',{category:projectType,country:country.value});track('calculator_add_to_project',{category:projectType,country:country.value});
  const estimate=window.calculateProjectEstimate(area.value,projectType,selectedSegment(),country.value);
  const summary=`Proje türü: ${projectTypeLabel}\nYaklaşık alan: ${area.value} m²\nMalzeme segmenti: ${selectedSegment()}\nUygulama ülkesi: ${country.options[country.selectedIndex].text}\nTahmini fiyat aralığı: ${formatEuro(estimate.minimum)} - ${formatEuro(estimate.maximum)}\n${estimate.consultancyBonus?'Ek bilgi: 100 m² üzeri ekstrem proje için %10 mimarlık danışmanlık payı dahil.':''}`;
  document.querySelector('[name="location"]').value=country.options[country.selectedIndex].text;
  const message=document.querySelector('[name="message"]');message.value=`${summary}\n\nİhtiyacım / proje notlarım: `;document.querySelector('#iletisim').scrollIntoView({behavior:'smooth'});message.focus();
});
}

const contactForm=document.querySelector('#contact-form');
let formStarted=false;
contactForm.addEventListener('focusin',()=>{if(!formStarted){formStarted=true;track('form_start')}});
contactForm.addEventListener('submit',async event=>{
  event.preventDefault();
  const form=event.currentTarget;
  if(!form.reportValidity()) return;
  const data=new FormData(form);
  const feedback=document.querySelector('.form-feedback');
  const payload={name:data.get('name'),email:data.get('email'),phone:data.get('phone')||'',location:data.get('location'),message:data.get('message'),kvkk_consent:data.get('kvkk_consent')==='accepted'?'accepted':'not_accepted',page_url:location.href};
  const subject=encodeURIComponent(`Web sitesi proje talebi — ${payload.name}`);
  const body=encodeURIComponent(`Ad: ${payload.name}\nE-posta: ${payload.email||'Belirtilmedi'}\nTelefon: ${payload.phone||'Belirtilmedi'}\nKonum: ${payload.location}\n\nProje: ${payload.message}`);
  if(FORM_ENDPOINT){
    const submitButton=form.querySelector('button[type="submit"]');
    submitButton.disabled=true; feedback.textContent=tx('Talebiniz gönderiliyor…');
    try{
      const fsBody={'Ad Soyad':payload.name,'E-posta':payload.email||'Belirtilmedi','Telefon':payload.phone||'Belirtilmedi','Konum':payload.location,'Proje':payload.message,'KVKK onayı':payload.kvkk_consent,'Sayfa':payload.page_url,_subject:`odermimarlik.com — Yeni Proje/Teklif Talebi — ${payload.name}`,_template:'table',_captcha:'false',_honey:data.get('_honey')||''};
      if(payload.email) fsBody._replyto=payload.email;
      const response=await fetch(FORM_ENDPOINT,{method:'POST',headers:{'Accept':'application/json','Content-Type':'application/json'},body:JSON.stringify(fsBody)});
      const result=await response.json().catch(()=>({}));
      if(!response.ok||String(result.success)!=='true') throw new Error('form_endpoint_failed');
      track('generate_lead',{lead_method:'formsubmit',service:'genel_proje_talebi',city:payload.location});
      feedback.textContent=tx('Talebiniz ulaştı. En kısa sürede sizinle iletişime geçeceğiz.'); form.reset();
    }catch(error){
      track('form_error',{lead_method:'formsubmit'});feedback.textContent=tx('Gönderim şu anda tamamlanamadı. WhatsApp’tan yazabilir veya info@odergroup.com.tr adresine e-posta gönderebilirsiniz.');
    }finally{submitButton.disabled=false}
    return;
  }
  // Until a real provider endpoint is configured, preserve a transparent fallback without counting a lead.
  if(!CONTACT_EMAIL){feedback.textContent='Form sağlayıcısı henüz yapılandırılmadı. WhatsApp’tan yazabilirsiniz.';return}
  window.location.href=`mailto:${CONTACT_EMAIL}?subject=${subject}&body=${body}`;
  feedback.textContent='E-posta taslağı oluşturuldu. İletmek için e-posta uygulamanızdan gönderin.';
});
