// Corrector de postura de la muestra. El vídeo se analiza en el móvil y no se sube a ningún sitio.
(function () {
  var EJ = {
    sentadilla: { nombre: 'Sentadilla', como: 'Ponte de lado al móvil, que se vea todo el cuerpo. Haz 3 o 4 sentadillas.' },
    peso: { nombre: 'Peso muerto', como: 'Ponte de lado al móvil, que se vea todo el cuerpo. Haz 3 o 4 repeticiones.' },
    plancha: { nombre: 'Plancha', como: 'Móvil en el suelo, de lado, que se vea todo el cuerpo. Aguanta la plancha.' }
  };
  var COL = ['#2ecc71', '#ffb020', '#e74c3c'];
  var css = document.createElement('style');
  css.textContent = '#nfc-b{position:fixed;right:12px;bottom:150px;z-index:60;border:0;border-radius:40px;background:#BCFC14;color:#10150a;font:800 15px system-ui,sans-serif;padding:13px 18px;box-shadow:0 6px 20px #0008;cursor:pointer}' +
    '#nfc{position:fixed;inset:0;z-index:90000;background:#141414;color:#fff;overflow:auto;font:16px/1.45 system-ui,sans-serif;padding:16px}' +
    '#nfc .c{max-width:520px;margin:auto}#nfc h2{margin:4px 0 8px;font-size:22px}#nfc p{margin:8px 0;color:#c8d0cd}' +
    '#nfc button,#nfc .g{display:block;width:100%;box-sizing:border-box;border:0;border-radius:12px;padding:13px;margin:8px 0;font:800 16px system-ui,sans-serif;text-align:center;cursor:pointer;background:#232b2e;color:#fff}' +
    '#nfc .g{background:#BCFC14;color:#10150a}#nfc .on{outline:3px solid #BCFC14}#nfc ol{padding-left:20px}#nfc li{margin:5px 0}' +
    '#nfc canvas,#nfc img{width:100%;border-radius:12px;display:block;background:#000}#nfc input[type=number]{width:60px;font-size:16px;border-radius:8px;border:0;padding:6px}' +
    '#nfc .m{border:2px solid;border-radius:14px;padding:8px;margin:12px 0}#nfc small{color:#9aa8a4}';
  document.head.appendChild(css);
  var btn = document.createElement('button');
  btn.id = 'nfc-b'; btn.type = 'button'; btn.textContent = '📷 Corregir mi postura';
  document.body.appendChild(btn);

  var box, ej = 'sentadilla', modelo, video, puntos = [], anim = 0, url;
  function el(id) { return box.querySelector('#' + id); }

  function abre() {
    box = document.createElement('div'); box.id = 'nfc';
    box.innerHTML = '<div class="c"><button type="button" id="nx">✕ Volver a la app</button><h2>Corrige tu postura</h2>' +
      '<p>1. Elige el ejercicio</p>' + Object.keys(EJ).map(function (k) { return '<button type="button" data-e="' + k + '">' + EJ[k].nombre + '</button>'; }).join('') +
      '<p>2. Graba tu vídeo</p><ol><li id="nco"></li><li>Deja el móvil apoyado y colócate.</li><li><b>Al acabar, quédate parado 3 segundos.</b></li></ol>' +
      '<label class="g">🎥 Grabar mi vídeo<input type="file" id="nf" accept="video/*" capture="environment" hidden></label>' +
      '<p><small>No contar los primeros <input type="number" id="ni" min="0" value="13"> s ni los últimos <input type="number" id="nu" min="0" value="3"> s.</small></p>' +
      '<p id="ne"></p><div id="nr"></div><p><small>Tu vídeo se analiza en tu móvil y no se sube a ningún sitio. Es una ayuda orientativa, no médica. Incluido en los planes con entreno.</small></p></div>';
    document.body.appendChild(box);
    el('nx').onclick = cierra;
    [].forEach.call(box.querySelectorAll('[data-e]'), function (b) { b.onclick = function () { elige(b.dataset.e); }; });
    el('nf').onchange = function () { if (this.files[0]) analiza(this.files[0]); this.value = ''; };
    elige(ej);
  }
  function elige(k) {
    ej = k; el('nco').textContent = EJ[k].como;
    [].forEach.call(box.querySelectorAll('[data-e]'), function (b) { b.classList.toggle('on', b.dataset.e === k); });
  }
  function cierra() { cancelAnimationFrame(anim); if (url) URL.revokeObjectURL(url); url = null; box.remove(); box = null; }
  function di(t) { if (box) el('ne').textContent = t; }

  async function carga() {
    if (modelo) return modelo;
    var v = await import('/vendor/pose/vision_bundle.mjs');
    var w = await v.FilesetResolver.forVisionTasks('/vendor/pose');
    modelo = await v.PoseLandmarker.createFromOptions(w, { baseOptions: { modelAssetPath: '/vendor/pose/pose_lite.task' }, runningMode: 'IMAGE', numPoses: 1 });
    return modelo;
  }
  function espera(o, ev) {
    return new Promise(function (ok, mal) {
      var t = setTimeout(function () { mal(new Error('tiempo')); }, 15000);
      o.addEventListener(ev, function f() { clearTimeout(t); o.removeEventListener(ev, f); ok(); });
      o.addEventListener('error', function () { clearTimeout(t); mal(new Error('video')); }, { once: true });
    });
  }
  async function va(t) { var p = espera(video, 'seeked'); video.currentTime = t; await p; }

  function ang(a, b, c) {
    var x = Math.atan2(a.y - b.y, a.x - b.x) - Math.atan2(c.y - b.y, c.x - b.x), g = Math.abs(x * 180 / Math.PI);
    return g > 180 ? 360 - g : g;
  }
  // Devuelve {n: 0 bien | 1 ojo | 2 corregir, v: gravedad, txt, mal: tramos a pintar}
  function juzga(L, W, H) {
    var P = function (i) { return { x: L[i].x * W, y: L[i].y * H, v: L[i].visibility }; };
    var der = [8, 12, 24, 26, 28], izq = [7, 11, 23, 25, 27];
    var suma = function (a) { return a.reduce(function (s, i) { return s + (L[i].visibility || 0); }, 0); };
    var p = (suma(der) > suma(izq) ? der : izq).map(P);
    var o = p[0], h = p[1], c = p[2], r = p[3], t = p[4];
    if ((h.v + c.v + r.v) / 3 < 0.4) return null;
    var res = { p: p, n: 0, v: 0, txt: 'Bien colocado', mal: [] };
    if (ej === 'sentadilla') {
      var tr = Math.atan2(Math.abs(h.x - c.x), c.y - h.y) * 180 / Math.PI;
      res.dato = 'tronco ' + Math.round(tr) + '°'; res.v = tr;
      if (tr > 35) { res.n = tr > 45 ? 2 : 1; res.txt = 'Sube el pecho y mira al frente'; res.mal = [0, 1]; }
    } else if (ej === 'peso') {
      var cu = 180 - ang(o, h, c), ro = ang(c, r, t);
      res.dato = 'cuello ' + Math.round(cu) + '°'; res.v = cu;
      if (cu > 30) { res.n = cu > 45 ? 2 : 1; res.txt = 'Cuello en línea con la espalda: no levantes ni hundas la cabeza'; res.mal = [0]; }
      else if (ro < 100) { res.n = 1; res.v = 130 - ro; res.txt = 'Flexiona menos las rodillas y lleva la cadera atrás'; res.mal = [2, 3]; }
    } else {
      var ca = ang(h, c, t), baja = c.y > h.y + (t.y - h.y) * ((c.x - h.x) / ((t.x - h.x) || 1));
      res.dato = 'cadera ' + Math.round(180 - ca) + '°'; res.v = 180 - ca;
      if (ca < 167) { res.n = ca < 155 ? 2 : 1; res.txt = baja ? 'Sube la cadera y aprieta el abdomen' : 'Baja la cadera hasta alinear el cuerpo'; res.mal = [1, 2]; }
    }
    return res;
  }
  function pinta(cv, r) {
    var g = cv.getContext('2d'), w = Math.max(3, cv.width / 80);
    g.drawImage(video, 0, 0, cv.width, cv.height);
    if (!r) return;
    g.lineWidth = w; g.lineCap = 'round';
    for (var i = 0; i < 4; i++) {
      g.strokeStyle = COL[r.mal.indexOf(i) < 0 ? 0 : r.n];
      g.beginPath(); g.moveTo(r.p[i].x, r.p[i].y); g.lineTo(r.p[i + 1].x, r.p[i + 1].y); g.stroke();
    }
    r.p.forEach(function (q) { g.fillStyle = '#fff'; g.beginPath(); g.arc(q.x, q.y, w * 0.8, 0, 7); g.fill(); });
  }

  async function analiza(file) {
    cancelAnimationFrame(anim); el('nr').innerHTML = ''; puntos = [];
    try {
      di('Preparando el corrector (la primera vez tarda un poco)…');
      await carga(); if (!box) return;
      if (url) URL.revokeObjectURL(url);
      url = URL.createObjectURL(file);
      video = document.createElement('video'); video.muted = true; video.playsInline = true; video.preload = 'auto'; video.src = url;
      await espera(video, 'loadeddata');
      if (!isFinite(video.duration)) { var p = espera(video, 'seeked'); video.currentTime = 1e7; await p; }
      var dur = video.duration, ini = +el('ni').value || 0, fin = dur - (+el('nu').value || 0), aviso = '';
      if (fin - ini < 2) { ini = 0; fin = dur; aviso = 'Vídeo corto: lo analizo entero. '; }
      fin = Math.min(fin, ini + 60);
      var k = Math.min(1, 640 / Math.max(video.videoWidth, video.videoHeight));
      var cv = document.createElement('canvas');
      cv.width = Math.round(video.videoWidth * k); cv.height = Math.round(video.videoHeight * k);
      var paso = Math.max(0.2, (fin - ini) / 150), total = 0;
      for (var t = ini; t < fin - 0.01; t += paso) {
        await va(t); if (!box) return;
        cv.getContext('2d').drawImage(video, 0, 0, cv.width, cv.height);
        var d = modelo.detect(cv).landmarks[0], r = d && juzga(d, cv.width, cv.height);
        total++; if (r) { r.t = t; puntos.push(r); }
        di('Analizando… ' + Math.round((t - ini) / (fin - ini) * 100) + ' %');
      }
      if (puntos.length < total * 0.3 || !puntos.length) { di('No te veo bien. Graba de lado, con todo el cuerpo dentro y con luz.'); return; }
      di(aviso);
      await resultado(cv);
    } catch (e) { di('No he podido leer el vídeo. Prueba a grabarlo otra vez y abre la página con Chrome o Safari.'); }
  }

  async function resultado(cv) {
    var nr = el('nr');
    var malos = puntos.filter(function (r) { return r.n; }).sort(function (a, b) { return b.n - a.n || b.v - a.v; });
    var peores = [];
    malos.forEach(function (r) { if (peores.length < 3 && peores.every(function (q) { return Math.abs(q.t - r.t) > 1.5; })) peores.push(r); });
    var h = document.createElement('h2');
    h.textContent = !peores.length ? '🟢 Buena postura' : (peores[0].n === 2 ? '🔴 ' : '🟠 ') + 'Hay algo que corregir';
    nr.appendChild(h); nr.appendChild(cv);
    var bt = document.createElement('button'); bt.type = 'button'; bt.textContent = '▶ Ver a cámara lenta (0,4×)'; nr.appendChild(bt);
    var cerca = function (t) { return puntos.reduce(function (m, r) { return Math.abs(r.t - t) < Math.abs(m.t - t) ? r : m; }); };
    var bucle = function () {
      var r = cerca(video.currentTime); pinta(cv, Math.abs(r.t - video.currentTime) < 0.6 ? r : null);
      if (!video.paused && !video.ended) anim = requestAnimationFrame(bucle);
    };
    var reproduce = async function (desde) {
      cancelAnimationFrame(anim); video.pause(); await va(desde); video.playbackRate = 0.4; await video.play(); bucle();
    };
    bt.onclick = function () { reproduce(puntos[0].t); };
    for (var i = 0; i < peores.length; i++) {
      var r = peores[i]; await va(r.t); if (!box) return;
      var f = document.createElement('canvas'); f.width = cv.width; f.height = cv.height; pinta(f, r);
      var m = document.createElement('div'); m.className = 'm'; m.style.borderColor = COL[r.n];
      var im = document.createElement('img'); im.src = f.toDataURL('image/jpeg', 0.8); im.alt = 'Momento a corregir'; m.appendChild(im);
      var tx = document.createElement('p'); tx.textContent = 'Segundo ' + r.t.toFixed(1) + ' · ' + r.dato + '. ' + r.txt + '.'; m.appendChild(tx);
      var v = document.createElement('button'); v.type = 'button'; v.textContent = 'Ver ese momento';
      v.onclick = (function (s) { return function () { cv.scrollIntoView({ behavior: 'smooth' }); reproduce(Math.max(0, s - 1)); }; })(r.t);
      m.appendChild(v); nr.appendChild(m);
    }
    await va(peores.length ? peores[0].t : puntos[0].t); pinta(cv, peores[0] || puntos[0]);
  }
  btn.onclick = abre;
  if (location.hash === '#corregir') abre();
})();
