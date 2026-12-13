# Especificación: Seguridad operativa de tenants y entornos

## Contexto

JustiMobile usa una API NestJS con MongoDB Atlas y un frontend React/PWA. La arquitectura documentada despliega la app en Render y separa los datos de las empresas mediante `companyId` en una base compartida. Se necesita reducir el riesgo de escribir en una base de pruebas desde Producción y reforzar la verificación de aislamiento, secretos, aprovisionamiento y recuperación.

La feature 013 cubre el indicador de entorno de solo lectura para MASTER; no habilita cambiar la base desde la app.

## Actor

- Operador técnico que configura y despliega los servicios de Render y MongoDB Atlas.
- Usuario MASTER que selecciona el contexto de empresa, sin privilegios para cambiar el entorno de despliegue.
- Usuarios de empresa que solo pueden leer y modificar datos autorizados de su tenant.

## Resultado esperado

Sandbox y Producción tienen servicios de aplicación y conexiones de datos separados. La conexión Mongo se configura en el servicio de backend, nunca en el registro de una empresa ni desde el navegador. El backend aplica aislamiento por `companyId` autorizado y dispone de pruebas, auditoría y una estrategia verificable de respaldo y recuperación.

## Requisitos funcionales

### Entornos y secretos

1. La configuración de despliegue distingue Sandbox de Producción mediante servicios separados en Render y una etiqueta `DATA_ENVIRONMENT` coherente.
2. Cada servicio recibe un `MONGODB_URI` secreto correspondiente a su entorno. No se guarda una URI por empresa en MongoDB ni se expone en `VITE_*`, respuestas HTTP o logs.
3. La PWA solo muestra la etiqueta de entorno de solo lectura para MASTER. No existe una acción de interfaz que cambie `MONGODB_URI`, el servicio activo o el entorno.
4. Antes de habilitar escrituras en un servicio, un operador verifica que `/api/v1/health`, `DATA_ENVIRONMENT` y el secreto de conexión correspondan al mismo entorno.

### Aislamiento tenant

5. Se inventarían los modelos y operaciones que contienen datos tenant, clasificándolos como tenant-scoped o globales.
6. Para cada endpoint de lectura/escritura tenant-scoped, el backend resuelve el tenant desde la sesión y valida cualquier `X-Company-Id` contra el rol y las empresas autorizadas. El header por sí solo nunca concede acceso.
7. Las consultas, agregaciones, exports, operaciones offline/replay y tareas diferidas tenant-scoped aplican el filtro de empresa correspondiente.
8. Se incorporan pruebas negativas entre dos empresas para impedir lecturas, escrituras, enumeración y cambios de recursos ajenos. El acceso global MASTER debe ser explícito y autorizado.

### Persistencia e índices

9. Los documentos tenant-scoped almacenan `companyId` obligatorio, salvo las excepciones globales justificadas en el inventario.
10. Los índices únicos y de consulta se revisan para confirmar que incluyan `companyId` cuando la unicidad o el patrón de acceso sea tenant-local.
11. Cualquier cambio de esquema, validador o índice actualiza conjuntamente Mongoose, `$jsonSchema`, índices DB-First, aprovisionamiento/migración y pruebas. No se cambian datos existentes sin estrategia compatible.

### Operación y recuperación

12. Producción mantiene `DB_AUTO_SEED=false`; los cambios de schema/índices se ejecutan mediante un proceso de despliegue controlado, sin permitir seeds accidentales.
13. Se define y documenta la política de respaldo MongoDB Atlas, retención y objetivos de recuperación; se registra evidencia de una restauración de prueba antes del cierre.
14. Las acciones administrativas sensibles registran actor, `companyId`, operación y `requestId`, sin registrar tokens, URI ni credenciales.

## Requisitos no funcionales y restricciones

- La base sigue siendo compartida por tenants en esta feature; no se migra a una base por empresa.
- No se permite selección ni conmutación de MongoDB desde el frontend.
- El aislamiento y la autorización son server-side; filtros del frontend no sustituyen controles backend.
- No añadir secretos, credenciales ni datos de clientes al repositorio.
- Mantener compatibilidad con los datos actuales y evitar regresiones de POS/offline.
- La configuración exacta de Atlas y los objetivos de recuperación deben aprobarse antes del despliegue.

## Casos límite

- `DATA_ENVIRONMENT` ausente o distinto de `sandbox`/`production`: el entorno se considera no verificado; no se presume Producción.
- Una solicitud con `X-Company-Id` de otra empresa se rechaza para roles no autorizados.
- Una operación sin tenant válido no puede acceder a documentos tenant-scoped.
- Los recursos globales explícitos siguen accesibles solo mediante permisos MASTER existentes.
- Índices ya poblados o datos antiguos sin `companyId` requieren inventario y migración compatible; no se pueden borrar o reasignar automáticamente.
- Si una restauración de prueba falla o el entorno de respaldo no está disponible, el cierre de la feature queda bloqueado y se documenta el incidente.

## Criterios de aceptación

- [ ] Existe una configuración independiente de Render para Sandbox y Producción; cada servicio usa su propio secreto `MONGODB_URI` y etiqueta coherente.
- [ ] Ningún `MONGODB_URI` por empresa, secreto o acción de cambio de entorno existe en el frontend ni en datos de tenant.
- [ ] El inventario identifica los modelos y operaciones tenant-scoped/globales afectados, incluidos agregaciones y procesos diferidos aplicables.
- [ ] Las pruebas demuestran que Empresa A no puede leer ni modificar datos de Empresa B en las rutas y operaciones inventariadas.
- [ ] El header `X-Company-Id` no sustituye la autorización derivada de la sesión.
- [ ] Los índices y validadores revisados quedan documentados; los cambios necesarios mantienen compatibilidad y tienen prueba de regresión.
- [ ] Producción mantiene seeds deshabilitados y el aprovisionamiento de schema/índices tiene un flujo de ejecución controlado.
- [ ] La política de backup incluye valores aprobados de retención/RPO/RTO y existe evidencia de restauración.
- [ ] Las acciones administrativas relevantes generan auditoría segura con actor, empresa y `requestId`.
- [ ] Backend y mobile tests, typecheck y builds pertinentes pasan; README, MEMORY y execution reflejan evidencia real.
- [ ] No se introducen secretos ni cambios no aprobados en datos de producción.

## Decisiones aprobadas para implementar

Decisiones confirmadas por el usuario el 2026-12-13:

1. **Topología Atlas:** clústeres/proyectos separados entre Sandbox y Producción.
2. **Recuperación:** conservar backups durante 7 días, con RPO ≤1 hora y RTO ≤4 horas.
3. **Alcance:** inventariar todos los dominios (`users`, `companies`, `catalog`, `inventory`, `crm`, `sales`, `treasury`, `afip` y `master`) y los procesos offline relacionados.

La disponibilidad y el costo de las capacidades de backup que satisfacen estos objetivos deben verificarse en el plan Atlas antes de desplegar; no se presume que el plan actual las cubra.

## Supuestos

- Se conserva Render como plataforma de despliegue, coherente con la configuración actual del repositorio y la consulta del usuario.
- Se conserva el modelo actual de base compartida con `companyId`; una eventual base dedicada por empresa requiere una feature independiente.
- La feature 013 fue validada localmente antes de esta implementación; la configuración remota de servicios y secretos sigue siendo una tarea operativa separada.
