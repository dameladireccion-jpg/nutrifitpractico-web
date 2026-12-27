(function(){var q=new URLSearchParams(location.search);var ver=q.get('ver');if(ver!=='correo'&&ver!=='test'&&ver!=='hoy')return;
if(q.get('tab')==='comidas'){var t=[].slice.call(document.querySelectorAll('button,[role=tab]')).filter(function(b){return /Comidas/.test(b.textContent)})[0];if(t)t.click();}
var a=document.createElement('a');var src=(q.get('src')||'').replace(/[^a-z0-9_-]/g,'').slice(0,40);
a.href=ver==='test'?'/test?src='+(src||'web_test')+'&r=1':'/?src=demo_'+ver+'#planes';a.target='_top';a.textContent='Quiero la mía \u00b7 desde 39 \u20ac, pago único';
a.style.cssText='position:fixed;left:12px;right:12px;bottom:58px;z-index:99999;background:#BCFC14;color:#141414;font-weight:800;text-align:center;padding:14px;border-radius:30px;text-decoration:none;box-shadow:0 4px 18px rgba(0,0,0,.5)';
document.body.appendChild(a);document.body.style.paddingBottom='130px';})();
