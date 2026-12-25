# Bacano · Show Room · Barber Shop · Sistema VB (demo)

Demo de evaluación del **Sistema Vincular Business V27.57** (la misma base que Almacén RAVE, con todo su rediseño) con la **capa de barbería** de Bacano (Salta Capital, sucursales Centro y Norte).
Un solo archivo (`index.html`): página pública adelante y panel del equipo en `#acceso`.

**Demo en línea:** https://raveholding.github.io/Bacano/

- Página pública con turnero: `/`
- Acceso del equipo: `/#acceso`

| Usuario | Rol | PIN | Qué ve |
|---|---|---|---|
| Administrador | Dueño | 1111 | Todo, las dos sucursales (Resumen, RR. HH., liquidaciones, modelos de trabajo, configuración) |
| Julián Ferreyra | Encargado · Centro | 2222 | Su sucursal: hoy en el local, agenda, caja, barberos y liquidación, ranking, stock, campañas |
| Lucas Medina | Encargado · Norte | 3333 | Ídem, sucursal Norte |
| Tomás Gutiérrez | Barbero · Centro | 4444 | Su agenda, Vender, Club y **Mis números** |
| Recepción Centro · Micaela | Caja | 0000 | Hoy en el local, agenda, caja, Club y campañas de Centro |
| Recepción Norte · Rocío | Caja | 5555 | Ídem, Norte |

**Es una demo.** Servicios, precios, barberos, clientes, turnos y ventas son de ejemplo y se guardan sólo en el navegador de quien la prueba (*Configuración → Restablecer datos de demostración* vuelve al inicio). La factura ARCA es de demostración (sin validez fiscal).

## Qué cambió respecto de la versión anterior
La demo anterior era una aplicación aparte. Ahora corre **sobre el Sistema VB completo y actualizado**, así que suma todo lo nuevo del núcleo:
- **Diseño V27.2:** barra lateral por secciones con **Vender POS [F1]**, búsqueda global **Ctrl + K**, campana de avisos, avisos con número en el menú, **tema claro/oscuro**, panel «Hoy» en el Resumen y ayuda de una línea en cada pantalla.
- **Gestión de caja completa y multisucursal:** una caja por sucursal (Centro y Norte) más la caja principal del dueño, tablero del turno, pagos mixtos, vuelto, Fiado / Cuenta corriente, recargos por medio de pago, Corte X / Corte Z sellados, historial verificable y traspasos entre cajas.
- **Club Bacano completo:** sellos (cada visita cobrada suma uno, 10 = corte gratis; los productos no suman), niveles por consumo, cumpleaños, monedero, gift cards, cupones (BACANO10, VUELVE15, CUMPLE20) y la membresía **Bacano Pass**.
- **Recursos Humanos:** legajos de los 11 integrantes, fichaje por PIN, QR, NFC y geocerca, turnos de lunes a sábado (domingo cerrado), licencias con aprobación, documentos, reclutamiento, portal del empleado.
- **Atención al cliente** (CRM), **compras y proveedores** con cuenta corriente, presupuestos, mermas, importar/exportar y auditoría encadenada.


## V27.57 · Sistema nuevo adaptado a la barbería (01/12/2026)
Bacano pasó del núcleo V26.65 al **núcleo actual del Sistema VB (V27.57)**, el mismo de Almacén RAVE, y se le volvió a aplicar la capa de barbería. Se ven todas las mejoras de diseño y funciones de las últimas versiones:
- Diseño profesional en todas las pantallas: barra de pestañas abajo en el celular, **Launch pad**, Inicio más corto, tablas que pasan a tarjetas en el celular, ayudas largas plegadas, Caja con pasos y botones grandes, sin notas técnicas ni «[VERIFICAR]».
- Atención al cliente, asistente, precios y etiquetas, compras, RR. HH. y el resto de lo nuevo del núcleo. **Bacano no lleva** Mi portal, Finanzas, Contabilidad, Reparto ni Hoja de ruta: no aparecen en el menú, el Launch pad ni la búsqueda.
- **Vender (mostrador):** al cobrar un corte o servicio hay que elegir el **barbero que hizo el trabajo** (obligatorio) y se puede escribir un **detalle**. La venta queda registrada como un **turno más, ya atendido**, en la agenda y en la liquidación de ese barbero.
- Sin notificaciones push ni portero/seguridad (no forman parte de las demos).
- App instalable (PWA) con la marca de Bacano.
- Portada pública: el menú superior baja a cada sección y el logo abre el acceso del equipo (doble clic/toque, o 5 toques en 3 s).
- **Más de una sucursal es opcional**: en *Cajas y sucursales* hay un interruptor «¿Más de una sucursal?». Con «una sola» desaparecen los selectores y comparativas de sucursal y la sección de sucursales de la portada.

**Recompilar:** `cd fuente && IV=1 POS3=1 python3 build.py barber ../index.html` (genera también `sw.js`, los manifiestos y los íconos; necesita Python con Pillow y Node). La capa de barbería está en `fuente/capa-barberia/` (`patch_bc.py` la aplica sobre el código del núcleo).

## Lo propio de la barbería (sección «Barbería»)
- **Hoy en el local:** las sillas en vivo (atendiendo, libre, próximo turno), **Llegó → Empezar → Cobrar** y la **cola de espera** para clientes sin turno.
- **Agenda de turnos:** grilla por día, sucursal y barbero, con estados (a confirmar, confirmado, en el local, atendiendo, atendido, no vino, cancelado), confirmación y recordatorio por WhatsApp, Google Calendar, reprogramación y control de superposición.
- **Turnero web en 4 pasos** (servicios → sucursal y barbero → día y horario libre → datos): el turno entra solo a la agenda como *a confirmar*.
- **Cobro en Vender:** el turno pasa a Vender con sus servicios, la propina y el socio; entra en la caja de la sucursal, guarda quién atendió, deja el turno atendido y suma el sello.
- **Barberos y liquidación:** alquiler de silla (monto fijo mensual) o comisión por corte (% configurable sólo por el administrador); propinas 100 % al barbero, productos 100 % a Bacano; liquidación con pago desde la caja y exportación a Excel.
- **Ranking y trazabilidad:** servicios, facturación, aporte a Bacano, ticket promedio, clientes que vuelven, servicios más pedidos y Centro vs. Norte.
- **Stock por sucursal:** cada venta descuenta de la sucursal que cobró; transferencias, conteos, ingresos e historial; pedido de reposición por proveedor por WhatsApp.
- **Campañas por WhatsApp** que se arman solas: recordatorio de mañana, recuperar inactivos, cumpleaños, a un sello del premio, segunda visita y pedir reseña (sólo a quienes aceptaron mensajes).
- **Página pública:** servicios, equipo, productos con disponibilidad por sucursal (pedido por WhatsApp para retirar), Club Bacano (alta y tarjeta) y sucursales con «Cómo llegar».

## Recorrido sugerido
1. Abrí la página pública y **reservá un turno** con un barbero de Norte.
2. Ingresá como **Recepción Norte (5555)**: el turno aparece en la agenda como *a confirmar*; confirmalo por WhatsApp.
3. En **Hoy en el local** tocá **Cobrar** en una silla ocupada: sumá propina, agregá una pomada en Vender y cobrá con F12.
4. Mirá **Gestión de caja** (Corte X / Z), **Barberos y liquidación**, **Ranking** y **Stock por sucursal**.
5. Ingresá como **Tomás (4444)** para ver la agenda y los números de un barbero.

## Cómo se compila
`fuente/` es la fuente del Sistema VB (Almacén RAVE, V26.65) con la capa ya aplicada. La capa está en `fuente/capa-barberia/` (`patch_bc.py`, `p11-barber.js`, `p11-pub-barber.html`, `bc_brand.py`); para aplicarla a una fuente nueva: `python3 capa-barberia/patch_bc.py <fuente>`.

```
cd fuente && python3 build.py barber ../index.html
```
Prueba en navegador real: `fuente/capa-barberia/pruebas/bc1.py`.

Límites honestos: el aislamiento de datos por sucursal en el servidor está pendiente (en la demo cada usuario ve su sucursal en las pantallas de barbería); textos legales son plantillas [VERIFICAR]; periféricos y NFC sin probar con equipos reales; ARCA real necesita el certificado del comercio.

Desarrollado por **VINCULAR BUSINESS** · Celular (387) 4484132 · https://www.vincularbusiness.com.ar/ · vincularbusiness@gmail.com · *“Tu idea, en buenas manos.”*

## V27.50 · Rediseño de pantallas (01/12/2026)
- Mismo rediseño que Almacén RAVE en las pantallas del sistema: Inventario de a 60 y en tarjetas en el celular, Caja con botones grandes arriba, Mermas, toda tabla que no entra pasa a tarjetas, ayudas largas plegadas en «ℹ️ Ayuda», notas técnicas fuera de la vista y sin marcas «[VERIFICAR]».
- Se agrega con `python3 tools/vb_diseno.py index.html`; el código está en `tools/vb_diseno.js`. Las pantallas de la barbería no se modificaron.

## V27.51 · Portada y sucursales opcionales (01/12/2026)
- **Menú superior de la portada pública** (Servicios, Equipo, Productos, Club Bacano, Sucursales): ahora bajan a su sección. Antes recargaban la página.
- **Acceso oculto al sistema en el logo**: doble clic (o doble toque) sobre el logo o el nombre, o 5 toques seguidos al logo en 3 segundos. El botón «Acceso del equipo» del pie se puede ocultar desde Configuración → Menú digital → Accesos (antes esa opción no hacía nada).
- **Más de una sucursal es opcional**: en *Cajas y sucursales* hay un interruptor «¿Más de una sucursal?». Con «una sola» se usa sólo la primera: desaparecen los selectores de sucursal, la comparativa Centro vs. Norte y, en la portada, el texto y la sección de sucursales. Sólo lo cambia el administrador y queda guardado.

## V27.59 · Fotos en el ticket y Apariencia (01/12/2026)
- En Vender, cada línea del ticket muestra la foto del producto (o su inicial si todavía no tiene foto).
- Configuración → Apariencia: Claro / Oscuro / Sistema con interruptores y «Tamaño de letra» Pequeña / Mediana / Grande (se guarda en cada equipo).

## V27.60 · Vender con tarjetas (01/12/2026)
- Vender con «⚡ Más vendidos», tarjetas con ✂️ para los servicios y la inicial para los productos, ticket fijo y barra inferior en el celular.
- Al tocar un servicio aparece enseguida «Barbero que hizo el trabajo» (antes recién al refrescar la pantalla).
- Los servicios ya no muestran el aviso «Sin stock» al agregarlos.

## Mejoras de Vincular Business (24/12/2026)
- Al marcar un artículo (toque, buscador o lector) el sistema pasa **siempre directo a la cantidad**; con Enter vuelve al buscador. En el celular aparece la barra de cantidad con − y +.
- Menú lateral que se pliega solo o queda fijo, y barra superior con botones parejos. No cambia funciones ni datos.
- Es una capa al final de `index.html` (`<script id="vb-mejoras">`). **Después de cada armado** hay que volver a aplicarla: `python3 <AlmacenRAVE>/tools/mejoras/inyectar.py index.html --sin-portal --sin-asistente` (repetible).
- 25/12/2026: este sistema no lleva asistente; queda oculto (no se borró nada).

## Control de caja (25/12/2026)
- Cierre ciego: quien atiende cuenta y entrega la caja sin ver ventas ni lo esperado (un solo recuento); el dueño o el encargado la revisa y la sella en «Control de caja».
- Queda registro de lo que se quita de un ticket, los tickets borrados, los descartados en pausa y lo que quedó cargado al cerrar el sistema, con un resumen por empleado.
- Rebajas grandes con permiso del encargado, conteo del día y pérdidas del mes. Se ajusta en Control de caja → Ajustes; se apaga en Módulos.
- Está en la capa `vb-mejoras`: al repetir `inyectar.py` sumar `--control`.
