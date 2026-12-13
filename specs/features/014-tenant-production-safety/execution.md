# Ejecución: Seguridad operativa de tenants y entornos

## Estado

Implementación local parcial. No cerrar la feature: falta completar el inventario de extremo a extremo y validar servicios, secretos, backups y restauración en Render/Atlas.

## Decisiones aprobadas

- Atlas: proyectos/clústeres separados para Sandbox y Producción.
- Retención de backups: 7 días; RPO ≤1 hora y RTO ≤4 horas.
- Alcance del inventario: `users`, `companies`, `catalog`, `inventory`, `crm`, `sales`, `treasury`, `afip`, `master` y procesos offline relacionados.
- No se modifican recursos remotos ni datos de Producción desde esta ejecución local.

## Implementación local

- `render.yaml` declara dos servicios independientes, `justimobile-pos-api-sandbox` y `justimobile-pos-api-production`, cada uno con `MONGODB_URI` no sincronizada y `DB_AUTO_PROVISION=false` / `DB_AUTO_SEED=false`. Sincronizar el blueprint puede crear o modificar servicios; aún requiere revisión y aprobación en Render.
- El backend bloquea el aprovisionamiento automático en Producción y exige `DATA_ENVIRONMENT=production` más `--confirm-production` para aprovisionar ese entorno desde CLI.
- El guard de autenticación exige tenant válido para usuarios no MASTER, valida la empresa seleccionada por `X-Company-Id` y mantiene las API Keys vinculadas a una empresa activa.
- Se reforzaron filtros tenant en usuarios, CRM, catálogo, inventario, ventas y tesorería; la agregación BI y las operaciones diferidas relacionadas conservan contexto tenant. Las lecturas de catálogo siguen permitiendo documentos globales según la regla existente.
- Los errores al validar empresa/configuración dejan de continuar con éxito o recurrir a configuración global cuando se solicitó una empresa inexistente o inválida.
- Las claves API requieren una empresa seleccionada y activa. La búsqueda de snapshots de cajero, las integraciones MASTER y la marca de empresa limitan sus consultas al contexto solicitado.
- Auditoría incluye `requestId`; `README.md` documenta el flujo operativo y los límites de verificación.

## Inventario estático parcial

| Dominio | Clasificación revisada | Evidencia / pendiente |
|---|---|---|
| `users` | Datos tenant-scoped; autenticación y operaciones de sesión se resuelven por identidad autenticada. | CRUD tenant filtrado. La búsqueda global por email y su unicidad siguen requiriendo decisión/migración; no cambiar índices sin resolver compatibilidad. |
| `companies` | Registro de plataforma global, accesible a MASTER; branding público es una excepción deliberada. | Rutas administrativas son MASTER-only. Se corrigió que un ID específico inválido no caiga sobre la empresa por defecto al guardar branding. |
| `catalog` | Mixto: documentos propios por tenant y documentos globales compartidos. | Filtros de lectura admiten global + tenant; escrituras quedan acotadas al tenant. Revisar legacy sin `companyId` antes de endurecer schemas. |
| `inventory` | Tenant-scoped; movimientos asociados a productos/empresa. | Controladores resuelven tenant y el servicio filtra producto/movimientos; transacciones conservadas. |
| `crm` | Tenant-scoped, incluidos clientes y descuentos de un solo uso. | Consultas y transacciones aplican el tenant; mantener pruebas negativas de descuento/replay. |
| `sales` | Tenant-scoped, incluidas ventas, caja, descuentos, anulaciones, consultas y BI. | Filtros en lecturas/escrituras y `$match` BI; procesos offline usan idempotencia. La restauración/replay real entre tenants no se probó contra MongoDB. |
| `treasury` | Tenant-scoped, incluidas cajas, operaciones y resúmenes. | Filtros en consultas y actualizaciones; siguen siendo necesarias pruebas de integración/concurrencia con MongoDB real. |
| `afip` | Configuración y secretos por empresa; `GLOBAL_CONFIG` solo para contexto global/empresa default. | Consultas y emisión se validan en los helpers de ventas; el flujo de ticket WSAA evita fallback global ante empresa tenant inexistente. Revisar llamadas directas al servicio fiscal como parte del cierre integral. |
| `master` | Configuración global explícita y operaciones administrativas; API Keys, webhooks y auditoría pueden tener alcance tenant. | Se añadieron fallos explícitos para empresa inválida/inexistente y se exige empresa en API Keys. El acceso global sigue reservado a MASTER. |

Esta tabla es un inventario de las rutas y operaciones revisadas durante la implementación, no una certificación exhaustiva de todos los procesos diferidos. No se encontró una tarea de worker independiente en el alcance examinado; la sincronización offline del POS es el proceso diferido relevante identificado.

## Validación local

Ejecutado el 2026-12-13:

- `npm --prefix apps\backend run test:ci` — 16 suites, 165 tests aprobados.
- `npm --prefix apps\backend run typecheck` — aprobado.
- `npm --prefix apps\backend run build` — aprobado.
- Suites focalizadas de AFIP, MASTER, ventas y compañías — 67 tests aprobados durante la iteración.
- Mobile: 12 tests, typecheck y build aprobados durante la validación de feature 013; no se modificó código mobile en esta feature.
- `render.yaml` se inspeccionó manualmente; no se pudo validar con parser YAML porque no hay una dependencia/parser disponible en el entorno. No se instaló tooling solo para esta validación.

## Pendientes que bloquean el cierre

1. Completar revisión ruta por ruta de filtros, índices, schemas, API Keys y procesos diferidos; documentar excepciones globales y datos legacy.
2. Confirmar compatibilidad de índices y estrategia para documentos sin `companyId` y unicidad de email; no ejecutar migraciones sin plan reversible.
3. En Render, revisar el diff del blueprint y configurar cada secreto `MONGODB_URI` manualmente; comprobar health y `DATA_ENVIRONMENT` en ambos servicios.
4. En Atlas, verificar costo/capacidad real de los objetivos aprobados y configurar backups con retención de 7 días y RPO ≤1 hora.
5. Ejecutar restauración de prueba en clúster aislado, medir RTO y validar consistencia. No restaurar sobre Producción.
6. La etiqueta de health reporta el entorno configurado, pero no demuestra que la URI apunte al clúster correcto.

No se ejecutaron cambios en Render/Atlas, migraciones, seeds, ni operaciones sobre datos reales.
