window.QFL={"url": "https://pvhfoqgcwlvtsxakmabn.supabase.co", "key": "sb_publishable_nXKlLCDhc8HVVBgBneWBgA_PPSZBPm6", "google": false, "mail": false, "support": ""};
/* counts how many times a page was opened and where from. numbers only, nothing about who */
QFL.seen=page=>{try{
  const u=navigator.userAgent;if(navigator.webdriver||/bot|crawl|spider|lighthouse|headless/i.test(u))return;
  let from='';try{from=new URL(document.referrer).hostname}catch{}
  const tag=new URLSearchParams(location.search).get('s'),K=[['tiktok',/tiktok|musical_ly|bytedance|trill/i],['instagram',/instagram/i],['snapchat',/snapchat/i],['youtube',/youtube|youtu\.be/i],['x',/twitter|^t\.co$|^x\.com$/i],['whatsapp',/whatsapp/i],['google',/(^|\.)google\./i]];
  const src=(K.find(k=>k[0]===tag)||K.find(k=>k[1].test(from))||K.find(k=>k[0]!=='google'&&k[1].test(u))||[from&&from!==location.hostname?'other':'direct'])[0];
  const d=new Date(),day=d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate(),k='seen:'+page;let first=true;
  try{first=localStorage.getItem(k)!==day;localStorage.setItem(k,day)}catch{}
  fetch(QFL.url+'/rest/v1/rpc/seen',{method:'POST',keepalive:true,headers:{apikey:QFL.key,'Content-Type':'application/json'},body:JSON.stringify({p_page:page,p_src:src,p_first:first})}).catch(()=>{})
}catch{}};
