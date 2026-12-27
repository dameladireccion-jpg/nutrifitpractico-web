// Demo abierta desde el test (ver=test), los correos (ver=correo) o /hoy (ver=hoy): barra de compra abajo.
// Desde test y correo dura 24 h en ese móvil; después se bloquea y queda el pago.
(function () {
  var q = new URLSearchParams(location.search), ver = q.get('ver');
  if (ver !== 'correo' && ver !== 'test' && ver !== 'hoy') return;
  var src = (q.get('src') || '').replace(/[^a-z0-9_-]/g, '').slice(0, 40) || (ver === 'correo' ? 'demo_correo' : 'demo_' + ver);
  if (q.get('tab')) {
    var re = q.get('tab') === 'comidas' ? /Comidas/ : /Entreno/;
    var t = [].slice.call(document.querySelectorAll('nav button')).filter(function (b) { return re.test(b.textContent); })[0];
    if (t) t.click();
  }
  // Ruta propia para contar aperturas en la analítica (correo / test).
  if (ver !== 'hoy' && location.pathname.indexOf('/muestra/') !== 0) history.replaceState(null, '', '/muestra/' + ver + location.search);

  var fin = 0;
  if (ver !== 'hoy') {
    try {
      var ini = +localStorage.getItem('nf_muestra_t');
      if (!ini || ini > Date.now()) { ini = Date.now(); localStorage.setItem('nf_muestra_t', ini); }
      fin = ini + 864e5;
    } catch (e) {}
  }

  var B = 'display:block;text-align:center;text-decoration:none;font-weight:800;border-radius:30px;padding:13px;margin-top:8px;border:2px solid #BCFC14;';
  var ref = '?client_reference_id=' + encodeURIComponent(src);
  function pago(texto, url, fuerte) {
    var a = document.createElement('a'); a.href = url + ref; a.target = '_top'; a.textContent = texto;
    a.style.cssText = B + (fuerte ? 'background:#BCFC14;color:#141414' : 'color:#fff;background:#141414');
    return a;
  }
  function texto(t, css) { var p = document.createElement('p'); p.textContent = t; p.style.cssText = 'margin:6px 0;text-align:center;color:#fff;' + (css || ''); return p; }
  var caja = document.createElement('div');
  function opciones() {
    caja.appendChild(texto('¿Te imaginas cargar la maleta sin acabar reventado, o subir las bolsas de Mercadona sin quedarte sin aire?', 'font-weight:800;font-size:16px'));
    caja.appendChild(texto('Cuidarte es eso: hacer tus cosas sin cansarte tanto.', 'font-size:14px;color:#BCFC14'));
    caja.appendChild(pago('Reservar comida y entreno · 59 €', 'https://buy.stripe.com/3cIdRaa4pgcB4refezdAk0O', true));
    caja.appendChild(pago('Reservar solo comida · 39 €', 'https://buy.stripe.com/28E28sccx0dDe1O6I3dAk0N'));
    caja.appendChild(pago('Reservar solo entreno · 39 €', 'https://buy.stripe.com/00w14oekFd0p6zm8QbdAk0R'));
    caja.appendChild(texto('Una sola vez · 28 días · no se renueva solo', 'font-size:12px;opacity:.75'));
  }
  function barra() {
    caja.style.cssText = 'position:fixed;left:12px;right:12px;bottom:58px;z-index:99999;box-shadow:0 4px 18px rgba(0,0,0,.5);border-radius:30px';
    var b = document.createElement('button'); b.type = 'button'; b.textContent = 'Quiero la mía · desde 39 €';
    b.style.cssText = B + 'width:100%;margin:0;background:#BCFC14;color:#141414;font-size:16px';
    b.onclick = function () {
      caja.textContent = '';
      caja.style.borderRadius = '18px'; caja.style.background = '#141414'; caja.style.padding = '8px 12px';
      opciones();
    };
    caja.appendChild(b);
    document.body.appendChild(caja);
    document.body.style.paddingBottom = '130px';
  }
  function cerrar() {
    caja.textContent = '';
    caja.style.cssText = 'position:fixed;inset:0;z-index:100000;background:rgba(20,20,20,.97);display:flex;flex-direction:column;justify-content:center;padding:24px;overflow:auto';
    caja.appendChild(texto('Se acabó tu día de prueba. ¡Gracias por curiosear!', 'font-size:22px;font-weight:800'));
    opciones();
    document.body.appendChild(caja);
    document.body.style.overflow = 'hidden';
  }
  if (fin && Date.now() >= fin) return cerrar();
  barra();
  if (q.get('pago')) caja.firstChild.click();
  if (fin) setTimeout(cerrar, fin - Date.now());
})();
