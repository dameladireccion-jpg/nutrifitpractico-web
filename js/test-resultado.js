// Resultado personalizado tras el test. Todo en el navegador: no se envía nada ni van datos en la URL.
(function () {
  var KEY = "nf_resultado";
  var LINK = {
    comida: "https://buy.stripe.com/28E28sccx0dDe1O6I3dAk0N",
    entreno: "https://buy.stripe.com/00w14oekFd0p6zm8QbdAk0R",
    ambos: "https://buy.stripe.com/3cIdRaa4pgcB4refezdAk0O"
  };
  var q = new URLSearchParams(location.search);
  var src = (q.get("src") || "web_test").toLowerCase().replace(/[^a-z0-9_-]/g, "").slice(0, 40) || "web_test";

  // Del envío de Tally solo se usan las opciones marcadas y el nombre.
  function leer(fields) {
    var r = { nombre: "", quiere: "ambos", claro: false, cuando: "", pereza: "" };
    var txt = [];
    // Tally puede mandar el texto o el id de la opción: se miran los dos.
    var ID = { "886052d4": "Pesar comida", "4d156ae7": "El gimnasio", "b5a1791f": "No tengo tiempo", "bb1ff5cc": "a tope",
      "382b80f9": "En la cena", "1b0dcc1e": "El finde", "5531aa88": "picoteo", "d4c65e28": "Comiendo fuera",
      "61191165": "Solo comida", "23de3b18": "Solo entrenar", "36edba2d": "Las dos cosas" };
    fields.forEach(function (f) {
      var t = String((f && f.title) || "");
      var a = (f && f.answer) || f || {};
      if (/c[oó]mo te llamamos/i.test(t)) {
        var n = [].concat(a.value !== undefined ? a.value : a.raw)[0];
        if (typeof n === "string") { n = n.trim().slice(0, 24); r.nombre = n.charAt(0).toUpperCase() + n.slice(1); }
      } else if (!/correo|instagram|comas/i.test(t)) {
        var s = JSON.stringify([a.value, a.raw]);
        Object.keys(ID).forEach(function (k) { if (s.indexOf(k) >= 0) s += " " + ID[k]; });
        txt.push(s);
      }
    });
    var all = txt.join(" | ");
    if (/Solo comida/i.test(all)) r.quiere = "comida";
    else if (/Solo entrenar/i.test(all)) r.quiere = "entreno";
    r.claro = /Solo comida|Solo entrenar|Las dos cosas/i.test(all);
    [[/En la cena/i, "la cosa se te suele torcer en la cena, cuando llegas sin fuerzas"],
     [/El finde/i, "entre semana vas bien, pero el finde se te escapa"],
     [/picoteo/i, "a media tarde aparece el picoteo"],
     [/Comiendo fuera/i, "comer fuera o en el curro te lo pone difícil"]
    ].some(function (p) { if (p[0].test(all)) { r.cuando = p[1]; return true; } });
    [[/Pesar comida/i, "lo de pesar la comida y usar ingredientes raros no va contigo"],
     [/El gimnasio/i, "en el gimnasio te sientes sin rumbo"],
     [/No tengo tiempo/i, "no te sobra el tiempo"],
     [/a tope/i, "empiezas con ganas, pero te cuesta mantenerlo"]
    ].some(function (p) { if (p[0].test(all)) { r.pereza = p[1]; return true; } });
    return r;
  }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function add(p) { for (var i = 1; i < arguments.length; i++) p.appendChild(arguments[i]); return p; }
  function boton(cls, texto, href) { var a = el("a", "rb " + cls, texto); a.href = href; return a; }

  function pintar(r) {
    var box = document.getElementById("test");
    if (!box || document.getElementById("resultado")) return;
    [].slice.call(box.children).forEach(function (c) { c.style.display = "none"; });
    var s = el("section"); s.id = "resultado";
    var plan = { ambos: "comida y entreno", comida: "empezar por la comida (y, si quieres, sumar el entreno)", entreno: "empezar por el entreno (y, si quieres, sumar la comida)" }[r.quiere];
    var porque = {
      ambos: "Porque quieres las dos cosas, y van mejor juntas en el mismo móvil.",
      comida: "Porque nos dijiste que empiezas por la comida. Puedes quedarte solo con eso, o sumar una rutina a tu medida para tener todo en un sitio.",
      entreno: "Porque nos dijiste que empiezas por moverte. Puedes quedarte solo con eso, o sumar el menú para tener todo en un sitio."
    }[r.quiere];
    if (!r.claro) porque = "Comida y movimiento van mejor juntos, y si prefieres solo una, también puedes.";
    add(s, el("h1", "", (r.nombre ? r.nombre + ", e" : "E") + "sto es lo que te encaja"));
    var nos = [r.pereza, r.cuando].filter(Boolean);
    if (nos.length) add(s, el("p", "rm", "Nos contaste que " + nos.join(" y que ") + "."));
    add(s, add(el("div", "rc"), el("b", "", "Te recomendamos " + plan), el("p", "", porque)));
    var ul = el("ul", "rl");
    if (r.quiere !== "entreno") add(ul, el("li", "", "🥗 Menú con comida del súper, sin pesar, y tu lista de la compra."));
    if (r.quiere !== "comida") add(ul, el("li", "", "💪 Rutina para casa o gimnasio, sesiones de 40-45 o 50-60 min."));
    add(ul, el("li", "", "📱 Todo en el móvil, marcando lo que haces."));
    add(s, el("h2", "", "Con esto vas a tener"), ul);

    var tab = r.quiere === "entreno" ? "entreno" : "comidas";
    var dplan = { ambos: "nutri_entreno", comida: "nutricion", entreno: "entreno" }[r.quiere];
    add(s, boton("toca", "Toca la app →", "/demo-app.html?plan=" + dplan + "&tab=" + tab + "&ver=test&src=" + encodeURIComponent(src)));

    var e = el("div", "re");
    add(e, el("h2", "", "¿Cuántas cosas has dejado de hacer sin darte cuenta de que las habías dejado?"),
      el("p", "", "🧳 Viajar sin pelearte con la maleta."),
      el("p", "", "🛍️ Que subir las bolsas no sea una etapa de montaña."),
      el("p", "", "⛰️ Hacer una ruta mirando el paisaje y no pensando en tus piernas."),
      el("p", "", "Cuidarte va de eso: de vivir más cómodo tu propia vida. Y si ya te cuidas, de vivirla todavía mejor."),
      el("p", "rf", "Ahora te toca a ti."));
    add(s, e);

    var p = el("div"); p.id = "precios";
    var ref = "?client_reference_id=" + encodeURIComponent(src);
    add(p, el("h2", "", "Quiero la mía"),
      boton("main", "Las dos: comida y entreno · 59 €", LINK.ambos + ref),
      el("p", "rs", "Las dos partes: sale a 2,11 € al día, en un solo pago."));
    var solos = [boton("sec", "Solo comida · 39 €", LINK.comida + ref), boton("sec", "Solo entreno · 39 €", LINK.entreno + ref)];
    if (r.quiere === "entreno") solos.reverse();
    add(p, solos[0], solos[1],
      el("p", "rs", "Pago único, 28 días, no se renueva solo. Al pagar nos cuentas qué no comes o qué ejercicio no quieres, y en unas 48 h tienes tu app. ¿Seguir después? Revisión y plan nuevo por 29 €, solo si tú quieres."),
      el("p", "rs", "En menos de 2 horas te llega también un correo con tu recomendación. No sustituye el consejo médico."));
    add(s, p);
    box.appendChild(s);
    window.scrollTo(0, 0);
  }

  window.addEventListener("message", function (ev) {
    if (ev.origin !== "https://tally.so") return;
    var d = ev.data;
    try { if (typeof d === "string") { if (d.indexOf("Tally.FormSubmitted") < 0) return; d = JSON.parse(d); } } catch (e) { return; }
    if (!d || d.event !== "Tally.FormSubmitted") return;
    var r = leer((d.payload && d.payload.fields) || []);
    try { sessionStorage.setItem(KEY, JSON.stringify(r)); } catch (e) {}
    pintar(r);
  });

  // Vuelta desde la demo («Quiero la mía»).
  if (q.get("r") === "1") {
    var r = null;
    try { r = JSON.parse(sessionStorage.getItem(KEY)); } catch (e) {}
    if (r) { pintar(r); var p = document.getElementById("precios"); if (p) p.scrollIntoView(); }
  }
})();
