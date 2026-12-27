// Resultado personalizado tras el test. Todo en el navegador: no se envía nada ni van datos en la URL.
(function () {
  var q = new URLSearchParams(location.search);
  var src = (q.get("src") || "web_test").toLowerCase().replace(/[^a-z0-9_-]/g, "").slice(0, 40) || "web_test";

  // Del envío de Tally solo se usan las opciones marcadas y el nombre.
  function leer(fields) {
    var r = { nombre: "", quiere: "ambos", emp: "Cuidarte no debería ser otro trabajo." };
    var txt = [];
    // Tally puede mandar el texto o el id de la opción: se miran los dos.
    var ID = { "382b80f9": "En la cena", "1b0dcc1e": "El finde", "5531aa88": "picoteo", "d4c65e28": "Comiendo fuera", "61191165": "Solo comida", "23de3b18": "Solo entrenar" };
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
    [[/En la cena/i, "Llegar sin fuerzas y encima pensar la cena cansa."],
     [/El finde/i, "El finde se lía. Le pasa a cualquiera."],
     [/picoteo/i, "Las tardes se hacen largas. Te entendemos."],
     [/Comiendo fuera/i, "Comiendo fuera no es fácil. Lo sabemos."]
    ].some(function (p) { if (p[0].test(all)) { r.emp = p[1]; return true; } });
    return r;
  }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }

  function pintar(r) {
    var box = document.getElementById("test");
    if (!box || document.getElementById("resultado")) return;
    [].slice.call(box.children).forEach(function (c) { c.style.display = "none"; });
    var s = el("section"); s.id = "resultado";
    var tab = r.quiere === "entreno" ? "entreno" : "comidas";
    var a = el("a", "rb", "Abrir mi app gratis →");
    a.href = "/app-prueba.html?plan=completo&tab=" + tab + "&ver=test&src=" + encodeURIComponent(src);
    var ya = el("a", "ry", "La quiero ya · desde 39 €"); ya.href = a.href + "&pago=1";
    if (r.nombre) { var n = "#n=" + encodeURIComponent(r.nombre); a.href += n; ya.href += n; }
    s.appendChild(el("h1", "", (r.nombre ? r.nombre + ", ¿te" : "¿Te") + " imaginas…"));
    ["cargar la maleta para irte de viaje sin acabar reventado?", "subir las bolsas de Mercadona sin quedarte sin aire?", "limpiar la casa sin tener que sentarte a la mitad?"].forEach(function (t) { s.appendChild(el("p", "rm", t)); });
    s.appendChild(el("p", "rc", "Cuidarte es eso: hacer tus cosas sin cansarte tanto."));
    a.textContent = "Pruébalo gratis un día →";
    s.appendChild(a);
    s.appendChild(ya);
    s.appendChild(el("p", "rs", "En un rato te llega al correo lo que te recomienda el equipo de NutriFit."));
    s.appendChild(el("p", "rs", "App de ejemplo · 24 horas · sin tarjeta"));
    box.appendChild(s);
    window.scrollTo(0, 0);
  }

  window.addEventListener("message", function (ev) {
    if (ev.origin !== "https://tally.so") return;
    var d = ev.data;
    try { if (typeof d === "string") { if (d.indexOf("Tally.FormSubmitted") < 0) return; d = JSON.parse(d); } } catch (e) { return; }
    if (!d || d.event !== "Tally.FormSubmitted") return;
    var r = leer((d.payload && d.payload.fields) || []);
    pintar(r);
  });

})();
