# Especificación: Sistema visual operativo para la PWA

## Contexto y problema

La PWA cubre operaciones de caja, ventas, clientes, productos, inventario, tesorería, BI y administración. La revisión de diseño encontró una identidad azul institucional reconocible, pero aplicada con variaciones de color, degradados y estilos por componente; además, las jerarquías visuales, la navegación móvil, la presentación del modo oscuro y algunos patrones de accesibilidad no son uniformes entre módulos.

El inicio no siempre prioriza la situación operativa del usuario. En pantallas de trabajo se repiten franjas de título centradas y controles de baja densidad, mientras que formularios, filtros, navegación fija y estados usan convenciones distintas. El login también dedica una proporción considerable de la pantalla a la marca antes de presentar el formulario.

## Actores

- Cajeros que usan ventas, cobros y apertura/cierre de caja desde escritorio o móvil.
- Administradores y supervisores que consultan clientes, productos, inventario, tesorería e informes.
- Usuarios CRM y de administración Master con navegación y permisos propios.
- Personas que navegan con teclado, lectores de pantalla o preferencias de movimiento reducido.
- Equipo de desarrollo que mantiene los componentes compartidos y los módulos de la PWA.

## Resultado esperado

La PWA mantiene la marca JUSTI y sus flujos por rol, pero presenta una interfaz coherente, responsive y accesible, con jerarquía orientada a la tarea operativa, tokens visuales reutilizables y estados claros en tema claro y oscuro.

La dirección de diseño será la de un **puesto de control operativo**: el azul identifica estructura y acciones, las superficies mantienen baja distracción y los estados de caja, sincronización y atención se expresan semánticamente. No se convierte cada pantalla en una cuadrícula uniforme de tarjetas.

## Requisitos funcionales

1. La interfaz debe compartir tokens semánticos para color, tipografía, superficies, bordes, espaciado, foco y estados, aplicados de forma consistente en el shell y los módulos incluidos.
2. La paleta base objetivo debe conservar el azul institucional y limitarse a estos seis valores de referencia:
   - Azul JUSTI: `#1B5E91`.
   - Azul de navegación: `#4B88BC`.
   - Fondo papel frío: `#F7FBFF`.
   - Tinta: `#1E293B`.
   - Estado operativo correcto: `#059669`.
   - Atención pendiente: `#D97706`.
   Los errores y acciones destructivas deben usar un token semántico de peligro separado; no deben confundirse con estados de advertencia o selección.
3. La tipografía debe establecer IBM Plex Sans como familia principal e IBM Plex Mono únicamente para importes, identificadores y datos tabulares que se beneficien de ancho estable. Las fuentes deben servirse localmente, incluir su licencia y no generar solicitudes de runtime a terceros.
4. Las pantallas principales deben conservar una jerarquía semántica y visual consistente: un título principal `h1`, contenido alineado a la izquierda, acción primaria identificable y agrupación clara de filtros, contenido y estados.
5. Inicio debe priorizar la información pertinente al rol y el estado operativo. Para un cajero, el estado de caja y la acción disponible para el turno deben ser más prominentes que los accesos secundarios. Los permisos y acciones actuales no deben cambiar.
6. La navegación de escritorio, el menú lateral y la barra inferior móvil deben compartir lenguaje visual y comunicar claramente destino y selección actual sin alterar las rutas ni los permisos por rol.
7. La navegación inferior y el contenido desplazable deben respetar las áreas seguras de dispositivos móviles, evitar cubrir controles y seguir siendo utilizables en anchos de 320 px o superiores.
8. Los componentes compartidos de formulario, filtros, botones, tarjetas, tablas/listas, alertas y diálogos deben tener estilos consistentes, estados de foco visibles y presentación equivalente en tema claro y oscuro.
9. Cada campo editable debe tener un nombre accesible; cada botón solo con ícono debe describir su acción; la opción de navegación actual y los estados asíncronos relevantes deben exponerse a tecnologías asistivas.
10. Las animaciones no esenciales deben respetar `prefers-reduced-motion`. La reducción de movimiento no debe ocultar estados ni impedir completar una acción.
11. Los colores de texto y controles deben satisfacer los contrastes WCAG 2.2 AA aplicables: al menos 4.5:1 para texto normal y 3:1 para texto grande y componentes gráficos esenciales.
12. El login debe mantener la marca, pero reducir el espacio que antecede al formulario y conservar una composición cómoda en móvil y escritorio.

## Requisitos no funcionales

- Mantener TypeScript estricto y separar estilos/tokens compartidos de las decisiones visuales propias de cada dominio.
- Reutilizar componentes existentes cuando reduzcan duplicación real; no crear un componente genérico monolítico que acumule variantes de todos los módulos.
- Preservar el comportamiento, contenido y estados de carga, vacío, error, offline y permisos por rol.
- No modificar API, backend, contratos, autenticación, autorización, cálculos, monedas, transacciones, persistencia offline ni reglas de negocio.
- No añadir una dependencia npm para fuentes si los archivos WOFF2 locales y su licencia resuelven el requisito.
- Mantener navegación por teclado, diseño responsive y soporte de tema claro y oscuro.

## Alcance

Incluye el sistema visual transversal de `apps/mobile` y su aplicación en:

- Shell general, navegación, cambio de tema, estados de conexión y footer.
- Autenticación y pantalla de login.
- Inicio y accesos operativos por rol.
- POS, CRM, productos, inventario, tesorería, BI, usuarios y administración Master.
- Componentes compartidos de filtros, formularios, alertas, tarjetas, tablas/listas y diálogos que aparezcan en esos módulos.
- Pruebas y documentación de la PWA únicamente cuando sean necesarias para validar o explicar el cambio.

La implementación puede realizarse por fases dentro de esta feature. El plan debe identificar componentes fuera de alcance si la revisión de impacto demuestra que no forman parte de una pantalla principal o de un patrón compartido.

## Exclusiones

- Cambios funcionales o de contrato en backend, API, modelos, DTO, OpenAPI o persistencia.
- Cambios de permisos, tenancy, ventas, pagos, cálculo de importes, cierre de caja o cola offline.
- Rediseño de `apps/agent`.
- Reemplazo de marca, logotipo, nombre comercial o contenido de negocio.
- Añadir telemetría o herramientas externas de análisis visual.

## Casos límite

- Vista móvil estrecha de 320 px, etiquetas largas y traducciones/cadenas extensas existentes.
- Diferentes roles con destinos de navegación y acciones permitidas distintos.
- Cajero con caja abierta, caja cerrada o acción bloqueada por permisos.
- Tema oscuro con controles, datos y alertas, incluidos estilos Tailwind existentes.
- Estados offline, ventas pendientes de sincronización, carga, error y listas vacías.
- Modal o panel lateral con contenido mayor al viewport y navegación por teclado.
- Preferencia `prefers-reduced-motion` activa.
- Nombres de empresa, usuario o sucursal largos y valores monetarios tabulares.

## Criterios de aceptación

- [x] Existe una fuente única de tokens visuales compartidos y los componentes modificados consumen tokens semánticos en vez de introducir nuevos colores hexadecimales arbitrarios para roles ya definidos.
- [x] IBM Plex Sans e IBM Plex Mono se sirven localmente; la licencia correspondiente queda incluida y no hay solicitudes externas de fuentes en runtime.
- [x] Todas las pantallas principales incluidas usan un `h1` y mantienen jerarquía visual coherente entre encabezado, acción, filtros y contenido.
- [x] Inicio destaca el estado de caja y la acción operativa pertinente para cajeros; conserva los accesos, los permisos y las acciones existentes.
- [x] Navegación de escritorio, drawer y barra móvil indican selección actual y conservan la navegación por rol; la barra móvil no tapa contenido ni controles en anchos de 320, 375 y 390 px, considerando el área segura.
- [x] Los componentes compartidos alcanzados presentan estados consistentes de reposo, hover, foco visible, deshabilitado, carga, error y tema oscuro cuando correspondan.
- [x] Los campos y acciones solo con ícono revisados tienen nombres accesibles; los estados importantes se anuncian de manera apropiada y sin anuncios redundantes.
- [x] Las animaciones no esenciales dejan de ejecutarse o se reducen cuando `prefers-reduced-motion` está activo.
- [ ] Se verifican contrastes WCAG AA exhaustivos en todas las pantallas autenticadas.
- [ ] No existe desbordamiento horizontal verificado en todas las pantallas autenticadas a 320, 375, 390, 768, 1280 y 1440 px.
- [ ] Los flujos autenticados de caja, ventas, pagos, CRM y sincronización conservan su comportamiento previo en validación manual.
- [x] Pasan tests mobile, typecheck y build; la ejecución documenta resultados visuales públicos y limita los casos autenticados.
- [x] No se modifican contratos backend ni se agregan dependencias npm sin justificación explícita.

## Supuestos y decisiones pendientes

- Se asume que el rediseño debe conservar la marca JUSTI y sus roles actuales; no se cambia identidad comercial.
- Las fuentes IBM Plex se obtendrán como archivos locales con licencia verificable. Si ya existe una fuente corporativa licenciada en el repositorio, se documentará la discrepancia antes de sustituirla.
- Se priorizarán los componentes compartidos y las pantallas de uso frecuente, pero la aceptación de consistencia cubre todas las pantallas principales incluidas; el plan puede dividir la aplicación por dominios sin reducir esa cobertura.
- La validación visual autenticada requiere cuentas de prueba autorizadas para los roles relevantes. Si no están disponibles, se registrará la limitación sin declarar esos flujos validados.
