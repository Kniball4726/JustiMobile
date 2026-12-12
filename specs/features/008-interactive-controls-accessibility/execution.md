# Ejecucion: Controles interactivos accesibles

## Estado

Implementación aplicada y validada.

## Cambios realizados

- Añadido foco visible global mediante `:focus-visible` en botones, enlaces, campos, selects y controles con roles interactivos.
- Añadido tratamiento semántico de `disabled` y cursor not-allowed.
- Añadidos tamaños y colores consistentes a checkbox/radio nativos con el color de marca.
- Añadidas áreas táctiles mínimas de 44 px en controles para dispositivos coarse y labels que contienen checkbox/radio.
- Convertido el control oscuro del drawer a `role="switch"` con `aria-checked`.
- Añadidos nombres accesibles a acciones icon-only de BI, Master, usuarios, ayuda, productos y CRM.

## Validación

| Comando | Resultado |
|---|---|
| `npm --prefix apps/mobile run typecheck` | Aprobado |
| `npm --prefix apps/mobile test` | Aprobado: 7 tests |
| `npm --prefix apps/mobile run build` | Aprobado |
| `git -C apps/mobile diff --check` | Aprobado |

## Evidencia Playwright

- Result: PASS.
- Browser: página pública de login en `http://127.0.0.1:5173/`.
- Console: 0 errores y 0 warnings.
- Network: no se encontraron solicitudes `[FAILED]` ni respuestas 400/500; recursos cargados con 200/304.
- Responsive: ancho de 320 px sin desbordamiento horizontal.
- Targets: después de corregir el login no quedaron controles visibles menores de 44 px en el viewport probado.
- Keyboard: Tab enfoca «Saltar al formulario de acceso», con outline sólido visible.
- Theme: alternancia a modo oscuro verificada.
- Reduced motion: emulación activa produjo transición efectiva de `1e-05s`.
- Capturas: `.playwright-cli/a11y-320-before.png`, `.playwright-cli/a11y-320-after.png` y `.playwright-cli/a11y-mobile-dark-before.png`.

## Revisión Syncfusion

No se instaló ninguna dependencia Syncfusion. El proyecto no usa componentes Syncfusion ni requiere reemplazar sus controles nativos/Tailwind.

Las tarjetas actuales pueden conservar su implementación nativa. Los patrones KPI, caja, clientes y empresas ya usan estructura coherente de encabezado, contenido, estado y acciones. No se encontró una mejora suficiente para justificar una migración a Syncfusion Cards.

## Pendientes

- Validar visualmente el objetivo táctil real en dispositivos móviles.
- Revisar sistemáticamente el resto de botones solo con icono fuera de los componentes corregidos.
- Completar una auditoría asistida con axe/Playwright autenticada para todas las vistas.
