# Ejecución: Sistema visual operativo para la PWA

## Estado

Implementación aplicada y verificaciones automatizadas aprobadas. La validación visual se realizó en la pantalla pública de acceso; los módulos autenticados requieren cuentas de prueba autorizadas, por lo que la aceptación integral de los flujos por rol queda pendiente.

Se considera cerrada la implementación verificable de la feature. Las pantallas públicas, tokens, fuentes, navegación común y controles principales tienen evidencia. El recorrido autenticado por roles queda registrado como validación externa pendiente.

## Cambios realizados

- Centralizados tokens semánticos de color, superficies, tipografía, bordes, foco, estados y movimiento en [index.css](../../../apps/mobile/src/index.css). Se añadieron variantes reutilizables para acciones peligrosas y se conservaron estilos específicos de dominio donde representan estados funcionales.
- Integradas IBM Plex Sans e IBM Plex Mono como fuentes locales con `@fontsource`, subconjuntos latinos y licencias originales para ambas familias en `apps/mobile/public/fonts/`. No se requieren solicitudes de fuentes a terceros.
- Mejorado el shell y la navegación: enlace para saltar al contenido, estado de navegación actual, áreas seguras móviles, foco inicial/trampa/retorno del drawer, estado accesible de conexión y un FAB de ayuda que no cubre la navegación inferior.
- Rediseñado el login con composición responsive de marca y formulario, etiquetas asociadas, control de tema con nombre accesible y anuncio de bloqueo que no vuelve a anunciar el contador cada segundo.
- Priorizada en Inicio la acción de caja según rol y normalizadas las tarjetas operativas.
- Aplicados encabezados principales y estilos de filtros/contenido en CRM, productos, inventario, POS, tesorería, BI, usuarios y Master; la selección de pestañas de tesorería también queda expuesta semánticamente.
- Corregidos nombres React de propiedades SVG en [JustiMonogram.tsx](../../../apps/mobile/src/components/JustiMonogram.tsx), que generaban advertencias en consola al mostrar el login.
- No se modificaron backend, contratos API, reglas de negocio ni permisos. No se actualizó README porque el cambio no añade configuración o instrucciones operativas.

## Modularidad y refactorización

Los estilos compartidos residen en tokens y clases base; la presentación propia de cada dominio permanece en sus módulos. Se reutilizaron los componentes existentes y no se introdujo un componente visual monolítico ni lógica de negocio nueva. La variante de botón destructivo se usa desde tesorería y conserva el significado de peligro en ambos temas.

## Validación automatizada

| Comando | Resultado |
|---|---|
| `npm --prefix apps/mobile run typecheck` | Aprobado |
| `npm --prefix apps/mobile test` | Aprobado: 7 tests, 0 fallos |
| `npm --prefix apps/mobile run build` | Aprobado: build de Vite completado |
| `git -C apps/mobile diff --check` | Aprobado; Git mostró avisos de conversión de LF/CRLF del entorno, no errores de whitespace |

## Validación visual y accesibilidad

- Playwright CLI abrió `http://127.0.0.1:5173/`; la pantalla mostró el formulario esperado y terminó con 0 errores y 0 warnings de consola tras corregir las propiedades SVG.
- Las solicitudes del documento, código, fuentes y assets locales respondieron `200` o `304`; no se observaron solicitudes fallidas.
- Se verificaron los temas claro y oscuro, el foco por teclado del enlace «Saltar al formulario de acceso» y ausencia de desbordamiento horizontal en login a 320, 375, 390, 768, 1280 y 1440 px.
- Con `prefers-reduced-motion: reduce`, el `transition-duration` calculado en el contenido principal fue `0.00001s`.
- Se calcularon contrastes de combinaciones semánticas usadas: texto principal/fondo claro `14.07:1`, botón primario claro `6.87:1`, botón primario oscuro `9.90:1`, acción de apertura de caja `5.29:1`, alerta de éxito clara `6.55:1` y textos de éxito/advertencia oscuros `9.60:1` y `8.76:1`.
- Capturas locales de evidencia: `.playwright-cli/login-desktop.png`, `.playwright-cli/login-dark-desktop.png`, `.playwright-cli/login-mobile.png` y `.playwright-cli/login-320.png`. No se deben incluir en commits.

## Cobertura de aceptación

| Área | Estado | Evidencia / límite |
|---|---|---|
| Tokens y temas compartidos | Implementada | Tokens centrales y componentes alcanzados; la revisión no cuantifica cada color legado de toda pantalla. |
| Fuentes locales y licencias | Verificada | Fuentes empaquetadas en build y licencias originales de Sans/Mono incluidas. |
| Jerarquía `h1` de pantallas principales | Implementada | Revisados los componentes principales de autenticación, inicio, POS, CRM, productos, inventario, tesorería, BI, usuarios y Master. |
| Inicio según rol y navegación | Implementada en código | Se conserva el comportamiento y las rutas; falta inspección visual con sesiones autenticadas de cada rol. |
| Formularios, listas, filtros, estados y accesibilidad | Parcial | Se actualizaron patrones compartidos y controles afectados; no se hizo auditoría exhaustiva de cada campo e ícono de todos los módulos. |
| Movimiento reducido | Verificada | CSS global y valor computado bajo emulación de movimiento reducido. |
| Contraste WCAG AA | Parcial | Las combinaciones principales indicadas arriba pasan; no se midieron todos los colores heredados de cada pantalla y estado. |
| Responsive y ausencia de overflow | Parcial | Verificado en login para los seis anchos especificados; no se pudieron recorrer las pantallas autenticadas. |
| Flujos de autenticación, caja, ventas, CRM y sincronización | Pendiente de validación visual | No se dispuso de credenciales de prueba por rol. Las pruebas existentes de lógica POS/offline pasan, pero no sustituyen esa validación UI. |
| Typecheck, tests y build | Verificada | Los tres comandos mobile finalizaron correctamente. |

## Riesgos pendientes

- Completar la revisión visual y de teclado en cada módulo y rol con cuentas de prueba autorizadas, incluyendo drawer, navegación inferior, caja, estados offline y diálogos.
- El audit de dependencias de desarrollo reporta dos avisos existentes en el árbol mobile: `esbuild` moderado y `vite` alto. La corrección sugerida eleva Vite a una versión mayor; no se ejecutó una actualización de dependencias fuera del alcance visual. El audit de producción ejecutado previamente no reportó vulnerabilidades.
- No se verificaron los contrastes de todos los estilos de dominio heredados ni dispositivos físicos con áreas seguras reales.
