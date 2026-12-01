/* Bacano: sin notificaciones push (no forman parte de las demos). Sólo queda lo que otros módulos usan: el ícono de campana y el aviso de «nube conectada». */
IC.bell='M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10 21a2 2 0 0 0 4 0';
const pushCloud=()=>typeof cl!=='undefined'&&cl&&cl.ready&&cl.online&&cl.comercio;
