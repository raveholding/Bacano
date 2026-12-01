/* Bacano: pantallas que no lleva (Mi portal, Finanzas, Contabilidad, Reparto y Hoja de ruta): se ocultan del menú, del Launch pad y de la búsqueda. */
['portal','finanzas','contable','reparto','copiloto'].forEach(k=>{if(typeof SCREENS!=='undefined'&&SCREENS[k])SCREENS[k].show=()=>false;});
