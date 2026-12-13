# MEMORY.md

## Resumen ejecutivo

JustiMobile es un monorepo SaaS multi-tenant para POS, CRM, tesorería, inventario, facturación AFIP/ARCA y cobros Mercado Pago. El producto está compuesto por una API NestJS, una PWA React y un agente Python experimental.

La evaluación se mantiene sobre el estado verificable del repositorio al 2026-12-13.

## Estado actual verificable

- Backend: 16 suites y 165 tests aprobados; typecheck/build aprobados al validar la feature 014 local.
- Mobile: 12 tests, typecheck y build aprobados al validar la feature 013.
- Backend y mobile tienen typecheck/build ejecutables.
- CI: typecheck, tests, build y audit de dependencias de producción para backend/mobile.
- Feature 005: CI/CD manual de Render, seed deshabilitado en producción y migración mobile aplicada.
- Feature 006: contexto tenant, protección de recursos MASTER, índices tenant-first y cifrado con contexto por empresa aplicado en primera fase.
- Feature 007: sincronización obligatoria entre AGENTS.md y MEMORY.md al cerrar cambios técnicos relevantes.
- Feature 008: controles nativos revisados para foco visible, estado disabled, área táctil y nombres ARIA; no se instaló Syncfusion.
- Feature 009: checkout CI inicializa los submódulos backend/mobile mediante `.gitmodules`.
- Feature 010: backend migrado a NestJS 11, Fastify 5, Mongoose 9 y Zod 4; audit de producción pasa el gate high.
- Feature 011: CI independiente por app backend/mobile (workflows en cada app).
- Feature 012: selector MASTER con acciones de crear/actualizar, vista global y configuración de marca aislada por empresa; sincronización de branding y acción «Configurar». Evidencia en specs/features/012-master-company-picker/execution.md.
- Feature 013: health informa `DATA_ENVIRONMENT` sin secretos y la PWA muestra una insignia de solo lectura solo a MASTER; tests, typecheck y build de backend/mobile aprobados. Configuración de servicios Render/secretos Atlas aún pendiente. Evidencia en specs/features/013-data-environment-indicator/execution.md.
- Feature 014: separación de servicios Render declarada en `render.yaml`; guardas de aprovisionamiento y filtros/fail-closed tenant reforzados en backend, con tests/typecheck/build locales aprobados. Inventario, validación de Atlas/backups/restauración y configuración remota siguen pendientes; no se considera cerrada. Evidencia en specs/features/014-tenant-production-safety/execution.md.
- Las features detalladas permanecen en `specs/features/<id>-<slug>/`; MEMORY.md es el resumen vigente y no reemplaza execution.md.
- La regla operativa completa permanece en [AGENTS.md](./AGENTS.md).

## Arquitectura consolidada

### Monorepo

```text
JustiMobile/
├── apps/backend/   # API NestJS + MongoDB
├── apps/mobile/    # PWA React/Vite
├── apps/agent/     # agente Python experimental
├── docs/           # manuales y análisis
├── .github/        # CI
├── package.json    # scripts (apps independientes)
├── AGENTS.md       # reglas operativas SDD
├── MEMORY.md       # memoria técnica del proyecto
└── specs/
    ├── templates/  # constitución y plantillas SDD
    └── features/   # especificación, plan y ejecución por cambio
```

### Backend

- NestJS 11 + Fastify 5 + TypeScript estricto.
- Mongoose 9 con MongoDB Atlas.
- Zod 4 para validación HTTP y `$jsonSchema` MongoDB para defensa DB-First.
- JWT access/refresh, roles, API keys, rate limiting y auditoría.
- Arquitectura modular por dominio:
  - `auth`, `users`, `companies`, `master`;
  - `catalog`, `inventory`, `crm`;
  - `sales`, `treasury`, `afip`.
- `AppModule` registra módulos, validación global y filtro central de errores.
- `main.ts` configura Helmet, compresión, CORS, request ID, Swagger y servicio de la PWA compilada.
- `database/db-provisioner.ts` aplica colecciones, schemas, índices y seeds.
- Las operaciones críticas usan sesiones/transacciones MongoDB.
- El contrato HTTP de errores está centralizado en `AllExceptionsFilter`.

### Frontend

- React 18 + Vite 8 + TailwindCSS.
- Navegación por hash y carga diferida de vistas.
- Servicios API centralizados en `services/api`.
- Hooks por dominio y componentes especializados.
- Estado de sesión, refresh token, tenant switch y branding centralizados.
- Sincronización delta de catálogo y tesorería.
- Cola offline persistida en IndexedDB/localStorage con idempotencia.
- PWA con navegación responsive y módulos por rol.

### Integraciones

- AFIP/ARCA: WSAA, WSFEv1, CAE, QR fiscal y notas de crédito.
- Mercado Pago: credenciales por tenant, checkout POS y webhook firmado.
- MongoDB Atlas: persistencia, transacciones e índices.
- Render: el blueprint declara servicios independientes Sandbox/Producción que cada uno construye backend y PWA; su sincronización y secretos remotos siguen pendientes.

## Invariantes de dominio

### Multi-tenancy

- `companyId` es la frontera principal de aislamiento.
- Los usuarios no MASTER solo pueden operar dentro de su tenant.
- El MASTER puede operar globalmente, salvo restricciones explícitas.
- Toda consulta debe incluir el filtro tenant correspondiente.
- El frontend nunca puede sustituir la autorización server-side.
- El catálogo admite contenido global y contenido propio del tenant.

### Seguridad

- Access tokens son de corta duración; refresh tokens se rotan y almacenan como hash.
- Las claves API externas se almacenan con hash y scopes.
- Los secretos de AFIP/Mercado Pago se cifran en reposo.
- Los webhooks deben validar firma y evitar duplicados.
- Los errores 5xx se registran con request ID y stack; los errores de negocio no deben revelar información interna.
- Los secretos de desarrollo no deben usarse como fallback en producción.

### Finanzas y stock

- Montos internos se representan en centavos.
- Ventas, anulaciones, movimientos de inventario, descuentos CRM y caja deben ser ACID.
- Cada venta tiene clave de idempotencia y número de comprobante únicos.
- El frontend mantiene una cola offline; el backend debe tolerar replay idéntico.
- AFIP y Mercado Pago son efectos externos: un fallo externo no debe deshacer una venta ya confirmada sin una política explícita de reintento.
- Las anulaciones deben revertir stock, descuento, caja y emitir nota de crédito cuando corresponda.

### Persistencia

- Cambios de contrato requieren actualizar Mongoose, `$jsonSchema`, índices y provisionamiento.
- Los índices tenant-aware deben acompañar consultas frecuentes.
- Los índices globales únicos deben revisarse cuidadosamente cuando el identificador sea semánticamente tenant-local.
- `db:provision` es idempotente y actualiza validadores e índices.
- Los seeds usan contraseñas configurables y no deben escribir secretos al repositorio.

## Contratos clave

- API base: `/api/v1`.
- Health: `/api/v1/health`.
- OpenAPI: `/docs` cuando está habilitado.
- Autenticación: `Authorization: Bearer <accessToken>`.
- Tenant contextual: `X-Company-Id` para sesiones que cambian de empresa.
- Errores:

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Mensaje seguro",
    "details": {},
    "requestId": "request-id",
    "timestamp": "ISO-8601",
    "path": "/api/v1/..."
  }
}
```

## Estado de pruebas y calidad

### Backend

- Jest con `ts-jest`, ejecución serial en CI.
- Cobertura actual: seguridad, HTTP, usuarios, catálogo, CRM, inventario, ventas, Mercado Pago, tesorería, compañías, master, AFIP y seeds.
- Las pruebas son principalmente unitarias/mocked; no existe una suite integrada automática contra MongoDB real.
- Los tests externos AFIP/Mercado Pago están simulados; no deben usarse como prueba de disponibilidad real.

### Mobile

- Pruebas Node `node:test` empaquetadas con esbuild.
- Cobertura actual: cálculos POS, pagos divididos, QR fiscal, recibos, merge delta y estados de producto.
- Falta cobertura automatizada amplia de componentes, hooks, navegación, autenticación y sync offline.

### CI

- Backend y mobile se validan por separado con Node.js 22.
- CI incluye typecheck, tests, build y audit de dependencias de producción.
- Falta una migración backend separada para resolver dependencias críticas reportadas por audit.
- No incluye `apps/agent`.
- No existe una suite integrada automática contra MongoDB real ni validación visual autenticada completa.
- No hay lint/format gate explícito.

## Riesgos y deuda técnica conocidos

1. **Agente fuera del sistema principal**
   - `apps/agent` está sin seguimiento Git y no participa en scripts raíz ni CI.
   - Debe definirse si será producto, herramienta interna o ejemplo antes de integrarlo.
2. **Cobertura de integración insuficiente**
   - No hay suite automática contra MongoDB real ni flujo end-to-end de POS.
   - Los escenarios críticos requieren pruebas de concurrencia, replay y rollback.
3. **Errores silenciosos**
   - Existen varios `catch` vacíos en frontend/backend para almacenamiento, caché o compatibilidad.
   - Cada uno debe justificar el fallback o emitir telemetría/error visible.
4. **Fallback de secretos**
   - `AuthService` contiene secretos JWT de desarrollo. Deben quedar estrictamente bloqueados fuera de desarrollo.
5. **Índices únicos**
   - `idempotencyKey` está definido como único global, aunque la consulta de replay usa tenant.
   - Confirmar intención antes de cambiar a índice compuesto `{ companyId, idempotencyKey }`.
6. **Pruebas frontend limitadas**
   - El runner actual no cubre UI ni interacción real.
   - Introducir framework de componentes/E2E solo después de definir prioridad y alcance.
7. **Configuración local**
   - Hay `.venv`, `node_modules`, `dist`, certificados y archivos locales ignorados.
   - Nunca incorporarlos al SDD ni al historial; deben permanecer fuera del repositorio.
8. **Dependencias y artefactos**
   - Los lockfiles deben mantenerse por app.
   - Los cambios de dependencias requieren revisión de licencia, seguridad y compatibilidad.
9. **Observabilidad**
   - Hay request IDs y logs estructurados, pero falta una política unificada de métricas, alertas y trazabilidad externa.
10. **Cierre operativo de feature 014**
   - No se verificó en Render/Atlas que los servicios apunten a clústeres separados ni que el plan Atlas cumpla retención de 7 días, RPO ≤1 h y RTO ≤4 h; falta restauración de prueba aislada.
   - Persisten documentos legacy sin `companyId` y la unicidad/identificación global de usuarios por email requiere una decisión de migración antes de alterar índices.
   - La revisión estática no certifica por sí sola todas las rutas diferidas ni el comportamiento ante datos MongoDB reales; queda por completar inventario y validar una restauración.

## Decisiones ya tomadas

- El backend es DB-First: los contratos de MongoDB son parte del diseño, no una consecuencia posterior.
- El frontend usa una PWA única para móvil y escritorio.
- La API utiliza `/api/v1` y el frontend resuelve su URL por `VITE_API_URL` o mismo origen.
- Las ventas usan idempotencia y transacciones ACID.
- Las operaciones offline se almacenan localmente y se sincronizan al recuperar conexión.
- Los secretos de integración se mantienen segregados por tenant.
- El despliegue de Render construye primero mobile y después backend.
- El idioma de producto/documentación es español.

## Comandos operativos confirmados

```powershell
# Validación completa
npm test
npm run typecheck
npm run build

# Backend
npm --prefix apps/backend run db:seed
npm --prefix apps/backend run start:dev
npm --prefix apps/backend run test:ci

# Mobile
npm --prefix apps/mobile run dev
npm --prefix apps/mobile test
npm --prefix apps/mobile run build
```

## Próximos pasos recomendados para migración SDD

1. Mantener una carpeta por cambio en `specs/features/<id>-<slug>/` con `spec.md`, `plan.md` y `execution.md`.
2. Definir ADRs para tenancy, idempotencia, integración fiscal y estrategia offline.
3. Añadir pruebas de integración MongoDB y E2E del flujo venta/cobro/cierre.
4. Incorporar el agente al alcance del monorepo o declararlo explícitamente fuera.
5. Añadir lint/format y escaneo de secretos/dependencias a CI.
6. Eliminar fallbacks de secretos de desarrollo en producción mediante validación de configuración al arranque.
7. Revisar índices únicos semánticamente tenant-local.
8. Medir cobertura por dominio y establecer umbral mínimo para rutas críticas.