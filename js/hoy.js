// Página del cartel: el código sale de la ruta (/hoy/vg2) para contar escaneos por zona
(function(){var m=location.pathname.match(/^\/hoy\/([a-z0-9]+)/),q=(location.search.match(/[?&]src=([a-z0-9_]+)/)||[])[1],src=m?"cartel_"+m[1]:q||"hoy_web";
document.querySelectorAll("a.test").forEach(function(a){a.href="/test?src="+src});
document.querySelectorAll("a.demo").forEach(function(a){a.href+="&src="+src});
document.querySelectorAll("a.buy").forEach(function(a){a.href+="?client_reference_id="+src});
var bs=document.querySelectorAll(".t button");bs.forEach(function(b){b.addEventListener("click",function(){
document.querySelectorAll(".t button,.p").forEach(function(e){e.classList.remove("on")});b.classList.add("on");document.getElementById(b.dataset.k).classList.add("on")})})})();
