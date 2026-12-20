// Loaded only on the public catalogue. Never sends form fields, file contents or full URLs.
(() => {
  const script = document.currentScript;
  if (!script || location.origin !== 'https://omarkhandji-commits.github.io' ||
      navigator.globalPrivacyControl || navigator.doNotTrack === '1' || navigator.webdriver) return;
  const endpoint = script.dataset.endpoint;
  if (!/^https:\/\/omkh-catalogue-count\.[a-z0-9-]+\.workers\.dev\/count$/.test(endpoint)) return;
  const path = location.pathname;
  const page = path.includes('/actors/') ? 'listing' : path.includes('/guides/') ? 'guide' :
               path.endsWith('/read-results.html') ? 'demo' : 'index';
  const kit = path.includes('/sheet-kit/');
  const tag = (location.search || '').match(/[?&]src=(linkedin|apify|sct|guide|n8n|make)(?:&|$)/)?.[1];
  const channel = kit && tag ? 'kit:' + tag : page;
  let off = false;
  const send = (slug,event) => {
    if (off || !/^[a-z0-9][a-z0-9-]{1,90}$/.test(slug)) return;
    try {
      fetch(endpoint, {method:'POST', mode:'no-cors', credentials:'omit', referrerPolicy:'no-referrer',
        redirect:'error', keepalive:true, body:[slug,channel,event].join('|')}).catch(()=>{});
    } catch {}
  };
  if (kit) {
    const actor = document.getElementById('actor');
    document.getElementById('file')?.addEventListener('change',()=>{off=true},true);
    if (actor && tag) send(actor.value,'view');
  }
  if (page === 'listing') {
    const slug = path.split('/').pop().replace(/\.html$/,'');
    if (slug !== 'index') send(slug,'view');
  }
  if (page === 'demo') {
    const selector = document.getElementById('actor');
    document.getElementById('file').addEventListener('change',()=>{off=true},true);
    document.addEventListener('catalogue-sample',()=>send(selector.value,'view'));
    if (document.getElementById('title').textContent.includes('Fictional')) send(selector.value,'view');
  }
  const click = e => {
    if (!e.isTrusted || off || (e.type==='auxclick' && e.button!==1)) return;
    if (page==='demo' && e.target.closest('#download') && document.getElementById('title').textContent.includes('Fictional')) {
      send(document.getElementById('actor').value,'csv'); return;
    }
    const a=e.target.closest('a[href]');
    if (!a) return;
    const m=/^https:\/\/apify\.com\/om_kh\/([a-z0-9-]+)(\/examples\/[^?#]+)?\/?(?:[?#].*)?$/.exec(a.href);
    if (m) send(m[1],m[2]?'example':'open');
  };
  document.addEventListener('click',click,true);
  document.addEventListener('auxclick',click,true);
})();
