# Ejecucion: Hardening multitenant

## Estado

Implementacion de la primera fase aplicada y cerrada. Se hardenearon contexto, recursos MASTER, indices y cifrado tenant. La barrera central completa para todo el acceso MongoDB, la matriz A/B real y la provision industrial quedan como segunda fase separada.

## Cambios realizados

- Creado TenantContext con AsyncLocalStorage e interceptor global.
- Endurecido JwtAuthGuard: X-Company-Id se valida contra existencia, estado y tipo MASTER humano.
- Añadida validacion assertActorTenantScope en helper tenant.
- Webhooks: listado, eliminacion y prueba usan companyId; la opcion delete/test ya no opera solo por ID.
- API keys: listado y revocación aplican tenant efectivo.
- Auditoría: listado y escritura aplican tenant; las acciones globales quedan separadas en la lógica existente.
- Indices: usuarios, ventas y recibos pasan a claves tenant-first. Provision elimina indices legacy conocidos.
- Cifrado: integraciones, WSAA y webhooks aceptan companyId para derivar clave; secretos heredados conservan fallback de descifrado global.
- Añadidas pruebas de cambio tenant, scope de actor y aislamiento por filtro en webhooks.
- README actualizado con el modelo de aislamiento.

## Validacion

| Comando | Resultado |
|---|---|
| `npm --prefix apps/backend run typecheck` | Aprobado |
| `npm --prefix apps/backend run test:ci` | Aprobado: 13 suites, 148 tests |
| `npm --prefix apps/backend run build` | Aprobado |
| `npm --prefix apps/mobile run typecheck` | Aprobado |
| `npm --prefix apps/mobile test` | Aprobado: 7 tests |
| `npm --prefix apps/mobile run build` | Aprobado |

## Refactorizacion

Se extrajo el contexto tenant en un modulo propio y el interceptor global evita acoplarlo a controladores individuales. Los filtros MASTER/tenant comparten helpers y no duplican comparaciones de companyId.

## Riesgos pendientes

- X-Company-Id permanece como mecanismo temporal de seleccion MASTER; debe migrarse a sesión tenant autorizada para evitar depender de estado frontend.
- No existe RLS equivalente en MongoDB; la barrera central sigue siendo aplicativa.
- Faltan dominios no cubiertos por repositorios compartidos y una auditoria automatizada de cada operación MongoDB sin tenant.
- Los indices nuevos requieren provision real en MongoDB para eliminar índices legacy y comprobar colisiones existentes.
- Los secretos heredados siguen siendo legibles solo como compatibilidad; conviene una migración idempotente posterior.
