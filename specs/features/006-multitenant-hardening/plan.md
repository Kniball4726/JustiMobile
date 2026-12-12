# Plan: Hardening multitenant

## Estrategia

Aplicar hardening en incrementos verificables. Primero definir el contexto y proteger recursos visibles en MASTER. Luego centralizar filtros en una capa repository/helper reutilizable, corregir indices y auditoria, migrar cifrado y cerrar con una matriz de aislamiento.

No intentar reemplazar todo el acceso MongoDB en una sola refactorizacion. Crear una lista de cobertura por coleccion y migrar dominios con pruebas focalizadas.

## Alcance incluido

- JwtAuthGuard y resolucion autenticada.
- Tenant helpers y contexto por request.
- Servicios de CRM, catalogo, inventario, ventas, tesoreria, usuarios y MASTER.
- Webhooks, API keys, auditoria y integraciones.
- Indices y provision MongoDB.
- Migracion segura de secretos y claves.
- Jobs, callbacks y dispatch asincrono.
- Tests unitarios e integracion focalizados.
- README si cambian APIs o configuracion.

## Alcance excluido

- Migracion a PostgreSQL RLS.
- Bases o schemas dedicados por tenant.
- Cambios de monedas, ventas, caja, pagos o facturacion.
- CAMBIO de roles RBAC existentes.
- Configuracion real de proveedores externos.
- Eliminacion del catalogo compartido.

## Archivos previstos

### Contexto tenant

- apps/backend/src/common/context/tenant-context.ts
- apps/backend/src/common/guards/jwt-auth.guard.ts
- apps/backend/src/common/helpers/tenant.helper.ts
- apps/backend/src/common/decorators/current-user.decorator.ts
- apps/backend/src/modules/auth/

### Persistencia

- apps/backend/src/database/indexes/collections.indexes.ts
- apps/backend/src/database/db-provisioner.ts
- apps/backend/src/database/json-schemas/
- apps/backend/src/database/migrations/
- Servicios con acceso directo a MongoDB.

### Modulos sensibles

- apps/backend/src/modules/master/services/webhooks.service.ts
- apps/backend/src/modules/master/services/audit.service.ts
- apps/backend/src/modules/master/services/api-keys.service.ts
- apps/backend/src/modules/master/services/mercadopago-master.service.ts
- apps/backend/src/modules/master/services/afip-master.service.ts
- apps/backend/src/modules/sales/
- apps/backend/src/modules/treasury/
- apps/backend/src/modules/users/
- apps/backend/src/modules/catalog/
- apps/backend/src/modules/crm/
- apps/backend/src/modules/inventory/

### Frontend

- apps/mobile/src/services/api/client.ts
- apps/mobile/src/utils/tenant-events.ts
- apps/mobile/src/hooks/useMasterCompanies.ts

Solo se modifica frontend si el contrato de seleccion tenant debe cambiar. No se debe guardar secretos o autoridad tenant en variables VITE.

## Fases

1. **Inventario y seguridad base**
   - Enumerar colecciones y operaciones MongoDB por tenant.
   - Identificar operaciones sin `companyId`.
   - Clasificar MASTER global, MASTER tenant, ADMIN, API key y recursos compartidos.
   - Crear matriz de pruebas A/B.

2. **TenantContext central**
   - Implementar AsyncLocalStorage o contexto equivalente.
   - Derivar el tenant en JwtAuthGuard desde JWT/API key.
   - Mantener seleccion MASTER solo despues de verificar autorizacion.
   - Exponer helpers minimamente acoplados.

3. **Repositorios y filtros automaticos**
   - Introducir helpers para filtros CRUD y aggregate.
   - Migrar dominios por prioridad: MASTER webhooks, users, catalog, CRM, inventory, sales, treasury.
   - Tratar catalogo global con una condicion OR controlada.

4. **Recursos MASTER y audit**
   - Aplicar `_id + companyId` a webhooks delete/test.
   - Separar auditoria tenant/global.
   - Vincular API keys a companyId y scopes.
   - Validar integraciones por empresa.

5. **Indices y provision**
   - Cambiar usuarios a indice compuesto tenant/email.
   - Cambiar ventas a indices compuesto tenant/idempotency y tenant/receipt.
   - Incluir migracion y provision DB-First.
   - Revisar indices existentes antes de despliegue.

6. **Secretos por tenant**
   - Agregar `companyId` como AAD o derivar clave por tenant.
   - Mantener backward compatibility con secretos heredados.
   - Migrar de forma idempotente.
   - Definir rotacion y fallo seguro.

7. **Workers y callbacks**
   - Propagar tenant a jobs, webhooks, callbacks y entregas.
   - Agregar validacion al inicio de operaciones asincronas.
   - Rechazar eventos sin tenant cuando no sean globales.

8. **Pruebas y validacion**
   - Tests unitarios y focalizados por dominio.
   - Tests cruzados Tenant A/B.
   - Reglas de acceso para MASTER/API key.
   - Auditoria de operaciones sin filtro.
   - `npm run typecheck`, `npm test` y `npm run build`.

## Prueba minima por fase

- TenantContext: prueba guard y request.
- Webhooks: Tenant A no puede leer, probar ni eliminar IDs de B.
- Users: ADMIN no puede modificar otro tenant.
- Sales: replay no cruza tenants.
- Catalog: SKU/barcode separados por tenant.
- Treasury: caja abierta separada por tenant.
- Audit: consulta tenant retorna solo tenant.
- Async: evento sin tenant falla o se descarta sin filtracion cruzada.

## Riesgos y mitigaciones

- **Cambio amplio:** migrar por dominio y no eliminar filtros existentes hasta probar reemplazo.
- **Catalogo global:** mantener tenantCondition explcita y probar catalogos de ambos tenants.
- **Master global:** conservar acceso solo para operaciones explicitamente globales.
- **Legacy sin companyId:** resolver como bloqueado o tenant existente validado, no asumir null como acceso global.
- **Migracion de indices:** evaluar colisiones heredadas y ejecutar migracion separada.
- **Rotacion de secretos:** realizar migracion reversible y sin revelar valores.
- **Performance:** medir filtros compuestos y evitar aggregate sin prefijo tenant.

## Reversion

- Mantener feature flags o flags de configuracion por fase si afecta comportamiento.
- Revertir repository central sin revertir datos.
- Mantener indices nuevos con rollbacks documentados.
- Si falla cifrado, detener escritura de nuevos secretos y conservar secretos heredados hasta corregir.

