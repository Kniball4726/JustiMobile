# Especificación: Mejoras de accesibilidad y consistencia visual del POS

## Contexto y problema

La revisión de `apps/mobile/src/modules/pos/**/*.tsx` identificó controles sin etiquetas accesibles asociadas, botones de solo ícono sin nombre accesible, estados asíncronos sin anuncios para tecnologías asistivas y un diálogo de pago QR sin semántica completa. También se observaron animaciones sin alternativa para movimiento reducido, transiciones globales `all` y textos/formateos inconsistentes.

## Actores

- Cajeros que usan el POS en escritorio o dispositivos móviles.
- Administradores que consultan y anulan ventas.
- Personas que usan teclado, lector de pantalla o preferencias de movimiento reducido.
- Equipo de desarrollo que mantiene la interfaz POS.

## Resultado esperado

El flujo POS mantiene su comportamiento de venta y cobro, y ofrece controles identificables y operables, estados comprensibles y formatos coherentes en móvil y escritorio.

## Requisitos funcionales

1. Los controles editables del POS deben tener una etiqueta programáticamente asociada y nombres `name` significativos cuando aplique.
2. Los controles de búsqueda y entrada no autenticada deben declarar una política de `autoComplete` adecuada para evitar sugerencias incorrectas del navegador.
3. Cada botón que solo muestra un ícono debe exponer un nombre accesible que describa su acción.
4. Los cambios asíncronos relevantes —errores, confirmaciones, carga, sincronización y emisión fiscal— deben anunciarse mediante regiones vivas o roles semánticos adecuados.
5. El modal de cobro QR debe identificarse como diálogo modal, tener un nombre accesible, contener el desplazamiento y permitir la interacción por teclado, incluyendo cierre con Escape y gestión/retorno del foco.
6. Los títulos de las vistas POS deben usar encabezados semánticos con jerarquía apropiada.
7. Las animaciones deben respetar `prefers-reduced-motion`; las transiciones deben enumerar propiedades en vez de usar `all`.
8. Placeholders y estados de carga deben usar el carácter de puntos suspensivos `…` y conservar texto útil para usuarios y tecnologías asistivas.
9. Las cantidades monetarias y fechas deben usar formateadores compartidos/localizados en lugar de formatos dispersos.

## Requisitos no funcionales

- Preservar el contrato backend, cálculos, permisos, idempotencia, persistencia offline y comportamiento del checkout.
- Mantener compatibilidad con tamaños de pantalla móvil y escritorio y con los temas claro y oscuro.
- Reutilizar componentes y formateadores existentes; evitar dependencias nuevas salvo necesidad justificada.
- Mantener TypeScript estricto y no agregar lógica monolítica a las vistas.

## Alcance

Incluye accesibilidad, semántica, movimiento, microcopy y formato de datos en el módulo POS mobile. Incluye los estilos compartidos únicamente cuando afectan controles POS.

Excluye cambios de API, reglas de negocio, cálculos financieros, persistencia, autenticación, permisos y rediseño visual general fuera del POS.

## Casos límite

- Los campos de solo lectura y los controles en tablas deben conservar contexto accesible sin volverse editables.
- Los errores y confirmaciones que aparecen y desaparecen no deben anunciarse repetidamente ni interrumpir innecesariamente.
- El modal debe conservar un comportamiento usable en pantallas pequeñas y cuando el contenido exceda el alto disponible.
- La reducción de movimiento no debe ocultar información ni impedir identificar una operación en curso.
- Los importes deben conservar la precisión y representación monetaria establecidas por el producto.

## Criterios de aceptación

- [x] Todos los controles editables del POS tienen nombre accesible; los campos que lo requieren tienen `name` y `autoComplete` explícitos.
- [x] Los botones de solo ícono del alcance exponen un `aria-label` descriptivo o texto visible equivalente.
- [x] Los estados asíncronos de pago, sincronización, errores y acciones de ventas se anuncian de forma apropiada.
- [x] El diálogo QR tiene semántica modal, nombre accesible, gestión de foco, cierre por teclado y scroll contenido.
- [x] Las vistas POS usan encabezados semánticos y mantienen orden jerárquico.
- [x] Las animaciones cumplen `prefers-reduced-motion` y no se introducen nuevas reglas `transition: all` en estilos usados por POS.
- [x] Los textos de carga/placeholders usan `…`; fechas e importes usan formateadores compartidos/localizados.
- [x] Las pruebas mobile, typecheck y build pasan.
- [ ] Se documentan pruebas manuales autenticadas de teclado y movimiento reducido.
- [x] No hay cambios en contratos backend ni en el comportamiento de ventas, pagos o cola offline.

## Supuestos y decisiones pendientes

- Se reutilizarán los formateadores existentes en `apps/mobile/src/utils/formatters.ts` cuando cubran el caso; cualquier excepción se documentará en la ejecución.
- La validación con lector de pantalla se realizará manualmente con las herramientas disponibles en el entorno; no se añadirá un runner o dependencia E2E como parte de esta feature sin necesidad demostrada.
