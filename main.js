const $=s=>document.querySelector(s),nav=$('nav'),menu=$('#menu'),set=o=>{nav.classList.toggle('open',o);menu.setAttribute('aria-expanded',o)};
menu.onclick=()=>set(!nav.classList.contains('open'));nav.onclick=e=>{if(e.target.closest('a'))set(false)};addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
$('#watch').onclick=()=>{const s=$('.screen'),f=document.createElement('iframe');f.src=`https://www.youtube-nocookie.com/embed/${s.dataset.v}?autoplay=1&rel=0`;f.title='KoraNova official trailer';f.allow='autoplay; encrypted-media; fullscreen; picture-in-picture';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';s.replaceChildren(f)};
document.querySelectorAll('.reel button').forEach(b=>b.onclick=()=>{$('#big').src=b.firstChild.src;$('dialog').showModal()});
const gone=i=>{i.parentNode.remove();if(!$('.reel button')){$('.reel').hidden=true;$('#nomedia').hidden=false}};
document.querySelectorAll('.reel img').forEach(i=>{const fail=()=>{if(i.dataset.r){i.src=i.dataset.r;delete i.dataset.r}else gone(i)};i.onerror=fail;if(i.complete&&!i.naturalWidth)fail()});

// Discord invite popup: all on-page Discord links open the same accessible dialog.
const discordPopup=$('#discord-popup');
const openDiscord=()=>{if(discordPopup&&!discordPopup.open)discordPopup.showModal()};
$('.discord-fab')?.addEventListener('click',openDiscord);
$('.discord-close')?.addEventListener('click',()=>discordPopup?.close());
document.addEventListener('click',e=>{const link=e.target.closest('a[href^="https://discord.gg/"]');if(link&&!link.closest('#discord-popup')&&discordPopup){e.preventDefault();openDiscord()}});
discordPopup?.addEventListener('click',e=>{if(e.target===discordPopup)discordPopup.close()});
