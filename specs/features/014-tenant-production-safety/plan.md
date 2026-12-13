# Plan: Seguridad operativa de tenants y entornos

## Alcance incluido

- Separar Sandbox y Producción en Render y MongoDB Atlas, con `MONGODB_URI` por servicio y manejo de secretos fuera del frontend.
- Auditar autorización tenant-aware y filtros `companyId` en modelos y operaciones backend.
- Añadir pruebas de aislamiento entre tenants en rutas de lectura/escritura, agregaciones, reportes y procesos offline aplicables.
- Revisar índices únicos, índices de consulta y validadores DB-First en el alcance auditado.
- Definir guardas para seed/provisionamiento y un flujo controlado de cambio de schema/índices.
- Definir política de backups y ejecutar una restauración de prueba aprobada.
- Verificar y documentar auditoría de acciones administrativas sensibles.

## Alcance excluido

- URI MongoDB configurable por empresa desde la aplicación.
- Conmutación de base de datos en tiempo de ejecución o desde un botón MASTER.
- Migración a una base o clúster por empresa.
- Cambios de Render/AWS en producción sin aprobación explícita y acceso operativo.
- Cambios a cálculos, contratos comerciales, flujos POS o modelo de roles no requeridos por los criterios.

## Archivos y módulos previstos

La lista final se cerrará después del inventario de datos y rutas. Se prevén cambios únicamente donde la evidencia muestre brechas:

- `render.yaml` y documentación de despliegue: servicios/entornos y configuración no secreta por servicio.
- `apps/backend/.env.example`, módulo `database/` y health check: configuración local segura, gates de provisioning y etiqueta de entorno.
- `apps/backend/src/common/helpers/tenant.helper.ts`, `common/interceptors/tenant-context.interceptor.ts` y guards: validación del contexto y rol.
- Módulos backend con datos tenant: `users`, `companies`, `catalog`, `inventory`, `crm`, `sales`, `treasury`, `afip`, `master`.
- `apps/backend/src/database/json-schemas`, `database/indexes` y provisionamiento/migraciones: cambios DB-First demostrados por el inventario.
- Suites `*.spec.ts` adyacentes a cada dominio; pruebas de aislamiento negativas.
- `apps/mobile` solo si se requiere mostrar o verificar el entorno establecido por la feature 013; no incluir URIs ni lógica de selección de DB.
- `README.md`, `MEMORY.md` y `specs/features/014-tenant-production-safety/execution.md`.

## Estrategia de implementación

1. Cerrar y validar feature 013 como prerequisito del indicador de entorno; su validación local quedó completada antes de esta implementación.
2. Aplicar las decisiones aprobadas: clústeres Atlas separados, backups por 7 días, RPO ≤1 hora, RTO ≤4 horas y auditoría de todos los dominios. No tocar configuración remota sin acceso y aprobación operativa.
3. Inventariar colecciones, schemas, índices, endpoints y procesos que lean o modifiquen datos tenant.
4. Añadir/actualizar pruebas de aislamiento antes de modificar filtros o índices.
5. Implementar los guardas y filtros faltantes usando helpers existentes; para cambios DB-First, incluir plan de compatibilidad/reversión.
6. Documentar la topología Render/Atlas y preparar la configuración versionada sin incluir valores secretos ni forzar una modificación de servicios remotos.
7. Configurar y validar servicios en Sandbox cuando exista acceso operativo; realizar la restauración de prueba y obtener aprobación antes de activar escrituras en Producción.

## Pruebas y validación previstas

- Backend: suites focalizadas por dominio, pruebas negativas de autorización y aislamiento, `npm --prefix apps/backend run test:ci`, typecheck y build.
- Mobile: tests/typecheck/build si cambia el indicador de entorno.
- Configuración: revisar que ambos health checks reporten el entorno esperado sin incluir secretos.
- Datos: pruebas con dos tenants sintéticos; nunca usar PII real en fixtures.
- Recuperación: registrar respaldo utilizado, fecha, entorno aislado, resultado de restauración y verificación de conteos/consistencia acordados.

## Riesgos y mitigaciones

- **Costo de clústeres separados y backup PITR:** verificar que el plan Atlas elegido soporte los objetivos aprobados y aceptar su costo antes del despliegue.
- **Fuga entre tenants en consultas existentes:** inventario completo y tests negativos previos al cierre.
- **Índices existentes incompatibles:** medir duplicados y planear migración reversible antes de crear índices compuestos.
- **Cambios de producción accidentales:** no ejecutar seeds ni migraciones destructivas; exigir Sandbox, aprobación y verificación del entorno.
- **Recuperación no disponible en el plan Atlas actual:** confirmar características y costo de backup antes de considerar el criterio satisfecho.
- **Acceso operativo externo no disponible:** no afirmar que Render, Atlas o la restauración se configuraron sin evidencia de la consola y una prueba real.

## Reversión

- Revertir cambios de código y despliegue por entorno sin alterar datos tenant.
- Restaurar índices previos solo con migración revisada y compatible; nunca eliminar datos para forzar una reversión.
- La restauración de backup se realiza primero en un entorno aislado, no sobre Producción.

## Dependencias

- Cierre validado localmente de `013-data-environment-indicator`.
- Acceso administrativo autorizado a Render y MongoDB Atlas para configurar entornos y probar backups.
- Decisiones Atlas/RPO/RTO/alcance aprobadas por el usuario (registradas en `spec.md`).
