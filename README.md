# Bacano · Show Room · Barber Shop · Sistema VB V29.10

Sistema de Bacano (barbería, Salta, sucursales Centro y Norte) armado desde la **fuente única** del Sistema Vincular Business (repo AlmacenRAVE): mismo diseño, módulos, funciones e íconos que Almacén RAVE y las demás demos.

**En línea:** https://raveholding.github.io/Bacano/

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

## Cómo se arma
No editar `index.html` a mano. En AlmacenRAVE: `sh tools/clientes/armar-bacano.sh <salida> <carpeta de este repo>`.
- Turnos: `fuente/modulos/capas/salud`. Lo propio de Bacano: `fuente/modulos/capas/bacano` y `tools/clientes/bacano_marca.py`.
- Ya no hace falta la capa `vb-mejoras` (`inyectar.py`): todo viene del núcleo.
- La versión anterior (V27.60, con su propia `fuente/`) quedó en el historial, commit `83dec09`.

## Lo propio de Bacano
- Barbero obligatorio al cobrar un servicio en Vender, con detalle opcional; queda como un turno atendido.
- Una o más sucursales, a elección (Gestión de caja → Cajas y sucursales).
- No lleva Mi portal, Finanzas, Contabilidad, Reparto, Hoja de ruta, notificaciones push ni asistente.
- Sin nube: los datos son de ejemplo y quedan en cada navegador.
