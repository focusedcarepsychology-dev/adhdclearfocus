/* Google Analytics loads only after the visitor agrees. No choice or "No" means no request to Google. */
(function(){
  'use strict';
  var ID='G-R8CLJRBNM0', KEY='acf-analytics-consent', bar, loaded=false;
  function read(){try{return localStorage.getItem(KEY);}catch(e){return null;}}
  function write(v){try{localStorage.setItem(KEY,v);}catch(e){}}
  function load(){
    if(loaded) return;
    loaded=true;window.acfAnalytics=true;
    // Setup must come before any event the page queued while it was loading.
    var queued=window.dataLayer.splice(0);
    window.gtag('js',new Date());
    window.gtag('config',ID);
    queued.forEach(function(x){window.dataLayer.push(x);});
    var s=document.createElement('script');
    s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;
    document.head.appendChild(s);
  }
  function clearCookies(){
    var parts=location.hostname.split('.'), domains=['',location.hostname];
    if(parts.length>1) domains.push('.'+parts.slice(-2).join('.'));
    document.cookie.split(';').forEach(function(c){
      var name=c.split('=')[0].trim();
      if(!/^_ga/.test(name)) return;
      domains.forEach(function(d){document.cookie=name+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/'+(d?';domain='+d:'');});
    });
  }
  function choose(v){
    var wasLoaded=loaded;
    write(v);
    if(bar){bar.remove();bar=null;}
    if(v==='granted') load();
    else{clearCookies();if(wasLoaded) location.reload();}
  }
  function button(text,value){
    var b=document.createElement('button');
    b.type='button';b.textContent=text;
    b.style.cssText='min-height:44px;padding:10px 18px;border-radius:10px;font:inherit;font-weight:600;cursor:pointer;border:1px solid #7fd6c8;background:#0A1628;color:#fff';
    b.addEventListener('click',function(){choose(value);});
    return b;
  }
  function ask(){
    if(bar) return;
    bar=document.createElement('section');
    bar.setAttribute('aria-label','Analytics choice');
    bar.style.cssText='position:fixed;left:12px;right:12px;bottom:12px;z-index:2147483000;max-width:640px;margin:0 auto;padding:16px;border-radius:14px;background:#0A1628;color:#fff;box-shadow:0 8px 30px rgba(0,0,0,.35);font-size:15px;line-height:1.5';
    var p=document.createElement('p');
    p.style.cssText='margin:0 0 12px;color:#fff';
    p.textContent='May we use Google Analytics to see which pages help people? It sets cookies. The site works the same either way. ';
    var a=document.createElement('a');
    a.href='/legal';a.textContent='Privacy information';a.style.cssText='color:#7fd6c8;text-decoration:underline';
    p.appendChild(a);
    var row=document.createElement('div');
    row.style.cssText='display:flex;gap:10px;flex-wrap:wrap';
    row.appendChild(button('No thanks','denied'));
    row.appendChild(button('Yes, that is fine','granted'));
    bar.appendChild(p);bar.appendChild(row);
    document.body.appendChild(bar);
  }
  document.addEventListener('click',function(e){
    var t=e.target.closest&&e.target.closest('[data-analytics-choice]');
    if(t){e.preventDefault();ask();}
  });
  var saved=read();
  if(saved==='granted') load();
  else if(saved!=='denied') ask();
})();
