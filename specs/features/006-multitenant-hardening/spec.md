# Especificacion: Hardening multitenant

## Contexto y problema

JustiMobile opera actualmente con aislamiento aplicativo mediante `companyId`, filtros de servicio y verificaciones de pertenencia. Esta aproximacion cubre muchos flujos y cuenta con pruebas de aislamiento, pero no proporciona una barrera central que impida una fuga si una nueva consulta, agregacion, borrado o worker olvida aplicar el filtro.

La revision multitenant encontro mejoras necesarias en:

- Operaciones de webhooks que pueden identificar recursos solo por ID.
- Contexto de tenant sin transporte central durante una ejecucion.
- Cambio de tenant MASTER mediante `X-Company-Id`, sin un modelo de autorizacion persistente separado.
- Indices globales que pueden impedir valores validos entre empresas.
- Cifrados dependientes de una clave global compartida.
- Auditoria que permite recibir `companyId` desde varios caminos.
- Falta de una matriz automatizada que cubra todos los tipos de operacion y recursos.

## Actores

- Usuarios MASTER que gestionan varias empresas.
- Administradores que operan una sola empresa.
- Cajeros, CRM y supervisores que realizan operaciones de negocio.
- API Keys externas asociadas a una empresa.
- Webhooks y procesos asincronos.
- Desarrolladores que crean nuevas consultas y servicios.

## Resultado esperado

Toda operacion autenticada utiliza un contexto tenant derivado de identidad autenticada y no de cabeceras o parametros client-only. Las consultas, escrituras, agregaciones, borrados y jobs quedan protegidos por una barrera central. Los recursos MASTER se validan por tenant, los indices se corrigen por empresa, los secretos mantienen relacion criptografica con su tenant y las pruebas verifican aislamiento cruzado.

## Requisitos funcionales

1. Cada request autenticada debe resolver un `TenantContext` con `companyId`, usuario y tipo de autenticacion.
2. El tenant debe provenir del JWT, API key o autorizacion MASTER registrada. Nunca de un encabezado cliente sin validacion.
3. Toda consulta de negocio debe aplicar `companyId` automaticamente o mediante un repositorio compartido.
4. Los repositorios compartidos deben cubrir find, findOne, insert, update, delete y aggregate.
5. Las operaciones que cambien o eliminen un recurso deben comprobar `_id + companyId`.
6. Los webhooks delete/test/list dispatch deben estar aislados por tenant.
7. La seleccion de empresa MASTER debe verificar que el actor tenga derecho a administrar la empresa.
8. Los indices sensibles deben ser tenant-first:
   - usuarios por empresa y email.
   - ventas por empresa e idempotency key.
   - ventas por empresa y numero de comprobante.
9. La auditoria debe derivar el tenant del actor, salvo acciones MASTER globales explicitamente clasificadas.
10. Los jobs, callbacks y webhooks deben transportar `companyId` como dato obligatorio.
11. Los secretos cifrados deben asociarse con contexto tenant mediante clave derivada o AAD.
12. Debe existir una matriz de pruebas A/B con dos tenants.

## Requisitos no funcionales

- Mantener MongoDB como Tier 1 shared schema.
- Mantener TypeScript estricto.
- No introducir RLS en MongoDB como sustituto inexistente; usar defensa en profundidad aplicativa.
- No modificar reglas financieras, transacciones ACID o idempotencia.
- No exponer tenants en logs, respuestas o mensajes de error.
- Mantener compatibilidad con MASTER global y API keys.
- No eliminar acceso global necesario a recursos base de catalogo.
- No incluir secretos ni datos reales de clientes en pruebas.

## Restricciones

- No cambiar el modelo de tenancy a bases o esquemas dedicados sin una feature separada.
- No modificar la configuracion de MONOGODB/PROVISION fuera del alcance tenant.
- Los recursos de catalogo global con `companyId: null` mantienen el comportamiento de catalogo compartido definido.
- `X-Company-Id` puede mantenerse temporalmente solo para compatibilidad, pero no como fuente confiable aislada.

## Casos limite

- Usuario intenta usar ID valido de otra empresa.
- MASTER humano cambia a empresa inexistente o no autorizada.
- API key intenta operar fuera de su empresa.
- Tenant ausente en usuario legacy.
- Recurso compartido de catalogo base combinado con recurso privado.
- Idempotency key duplicada entre dos tenants.
- Email o SKU duplicado dentro de tenant distinto.
- Auditoria global vs auditoria de tenant.
- Job asincrono ejecutado sin tenant.
- Webhook de tenant A enviado por una referencia conocida de tenant B.
- Cambio de estado o suspension de empresa.

## Criterios de aceptacion

- [x] Existe un contexto tenant central por request.
- [ ] Las consultas principales no aceptan `companyId` directo sin resolver identidad.
- [ ] Find, update, delete y aggregate tienen filtros tenant en operaciones alcanzadas.
- [x] MASTER solo puede seleccionar empresas existentes y suspendidas no se activan.
- [x] API keys nunca salen de su empresa.
- [x] delete/test/list de webhooks requieren tenant.
- [x] Indices tenant-first estan definidos y probados.
- [ ] Indices tenant-first fueron provisionados en MongoDB real.
- [ ] Los eventos asincronos incluyen tenant y conservan aislamiento.
- [x] Auditoria separa tenant y acciones globales.
- [x] Secretos integrados usan derivacion por tenant o compatibilidad heredada.
- [ ] Las pruebas cruzadas A/B cubren read, write, update, delete, aggregate y webhook.
- [ ] Se incluye una auditoria automatizada de operaciones MongoDB sin tenant.
- [x] Todos los tests, typecheck y build aplicables pasan.
- [x] spec.md, plan.md y execution.md estan completos.

