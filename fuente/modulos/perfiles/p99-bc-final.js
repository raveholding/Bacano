/* Bacano: pantallas que no lleva (Mi portal, Finanzas, Contabilidad, Reparto y Hoja de ruta): se ocultan del menú, del Launch pad y de la búsqueda. */
['portal','finanzas','contable','reparto','copiloto'].forEach(k=>{if(typeof SCREENS!=='undefined'&&SCREENS[k])SCREENS[k].show=()=>false;});
/* Vender sin foto: en vez del carrito gris, ✂️ para los servicios y la inicial sobre un color suave para los productos (como en las demos) */
(function(){const COL=['#fde8d7','#e3f0fb','#e6f5e9','#fbe7ef','#efe9fb','#fff4d6','#e0f4f4','#f6ece2'];
 function ico(){document.querySelectorAll('#pos-top .pt-ni').forEach(el=>{if(el.dataset.bci)return;el.dataset.bci='1';const b=el.closest('[data-id]');const id=b?b.dataset.id:'';const nm=((b&&b.querySelector('b'))||{}).textContent||'';
  let h=0;for(const ch of nm)h=(h*31+ch.charCodeAt(0))>>>0;el.style.background=COL[h%COL.length];el.style.color='#5a4a3a';el.style.fontWeight='700';
  el.textContent=String(id).startsWith('sv-')?'✂️':(nm.trim().charAt(0).toUpperCase()||'·');});}
 if(typeof posGrid==='function'){const _g=posGrid;posGrid=function(){const r=_g.apply(this,arguments);try{ico();}catch(e){}return r;};}})();
/* al agregar o quitar un servicio desde las tarjetas, la barra del barbero aparece o se va enseguida (antes recién al refrescar la pantalla) */
if(typeof posCart==='function'){const _c=posCart;posCart=function(){const r=_c.apply(this,arguments);try{if(typeof curScreen!=='undefined'&&curScreen==='vender'&&document.querySelector('.bc-vbar')){
 const svc=pos.lines.some(l=>String(l.pid).startsWith('sv-'));const has=!!document.querySelector('#bc-vb');if(!pos.bcSrc&&svc!==has)setTimeout(()=>{if(curScreen==='vender')rerender();},0);}}catch(e){}return r;};}
