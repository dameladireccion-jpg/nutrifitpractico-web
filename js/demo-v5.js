// App de prueba V5: solo desde el test, el correo o el escaneo (/hoy). Pone el nombre y quita lo que es de cliente.
(function () {
  var q = new URLSearchParams(location.search), ver = q.get('ver');
  if (ver !== 'test' && ver !== 'correo' && ver !== 'hoy') { location.replace('/test'); return; }
  window.nfV5 = true;
  var limpio = function (t) { return (t || '').replace(/[^\p{L} '-]/gu, '').trim().slice(0, 24); };
  var n = limpio(new URLSearchParams(location.hash.slice(1)).get('n'));
  try { if (n) localStorage.setItem('nf_nombre', n); else n = limpio(localStorage.getItem('nf_nombre')); } catch (e) {}
  n = n ? n.charAt(0).toUpperCase() + n.slice(1) : 'Ana';
  var f = document.getElementById('v5');
  f.addEventListener('load', function () {
    var d = f.contentDocument;
    if (!d || !d.body || d.location.href === 'about:blank') return;
    var css = d.createElement('style');
    css.textContent = '#wm,#wm2{filter:opacity(0)!important}.ampbar,.recal,#recal,a[href*="g.page"],a[href*="buy.stripe.com"]{display:none!important}body{padding-bottom:80px}';
    d.head.appendChild(css);
    function arregla() {
      var w = d.createTreeWalker(d.body, 4), t;
      while ((t = w.nextNode())) {
        if (/SCRIPT|STYLE/.test(t.parentNode.nodeName)) continue;
        var v = t.nodeValue.replace(/[\u200b-\u200d]/g, '')
          .replace(/.*dameladireccion@gmail\.com.*/g, 'App de ejemplo: los datos no son tuyos.')
          .replace(/\bDemo\b/g, n);
        if (v !== t.nodeValue) t.nodeValue = v;
      }
    }
    arregla();
    new MutationObserver(arregla).observe(d.body, { childList: true, subtree: true, characterData: true });
    var tab = q.get('tab');
    if (tab) [].slice.call(d.querySelectorAll('nav button')).some(function (b) {
      if (!(tab === 'comidas' ? /Comidas/ : /Entreno/).test(b.textContent)) return false;
      b.click(); return true;
    });
  });
  f.src = '/v5-k7q2m9.html';
})();
