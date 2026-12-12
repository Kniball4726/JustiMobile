# AGENTS.md

## Propósito

Este repositorio usa **Spec-Driven Development (SDD)**. Toda modificación funcional debe partir de una especificación verificable, continuar con un plan y terminar con evidencia de implementación y validación.

La [constitución SDD](./specs/templates/constitution.md) es normativa y prevalece sobre prácticas informales. Todo cambio debe producir `spec.md`, `plan.md` y `execution.md` dentro de `specs/features/<id>-<slug>/`.

## Memoria operativa obligatoria

Antes de iniciar un cambio, leer [MEMORY.md](./MEMORY.md) junto con esta guía. MEMORY.md resume el estado técnico, arquitectura, versiones, pruebas y riesgos conocidos del proyecto; AGENTS.md define las reglas de ejecución.

Al finalizar una feature que cambie arquitectura, stack, pruebas, CI/CD, capacidades, configuración o riesgos conocidos, actualizar:

- [MEMORY.md](./MEMORY.md): resumen vigente y estado verificable.
- `specs/features/<id>-<slug>/execution.md`: evidencia detallada de cambios, comandos y pendientes.

Si el cambio no afecta esos aspectos, puede omitir MEMORY.md, pero el execution.md sigue siendo obligatorio. Nunca dejar MEMORY.md contradictorio con el execution.md reciente. Ante un conflicto, prevalece la evidencia verificable de código y tests, y ambos documentos deben corregirse.

## Alcance del repositorio

- `apps/backend`: API NestJS 11, Fastify 5, Mongoose 9/MongoDB, Zod 4 y autenticación JWT.
- `apps/mobile`: PWA React 18 + TypeScript + Vite + Tailwind.
- `apps/agent`: servicio Python experimental basado en Google Antigravity. No forma parte todavía del build, CI ni scripts raíz.
- `docs`: manuales operativos y análisis funcional.
- `.github/workflows/ci.yml`: CI de backend y mobile.

## Flujo SDD obligatorio

1. **Especificación**
   - Identificar usuario/actor, contexto, resultado esperado y casos límite.
   - Registrar requisitos funcionales y no funcionales, restricciones y criterios de aceptación observables.
   - Para cambios transversales, especificar explícitamente el contrato backend/frontend.
   - Crear `specs/features/<id>-<slug>/spec.md`.
2. **Plan**
   - Enumerar archivos afectados, migraciones, compatibilidad, riesgos y estrategia de prueba.
   - Antes de implementar, confirmar decisiones ambiguas que afecten comportamiento, datos o seguridad.
   - Crear `specs/features/<id>-<slug>/plan.md`.
3. **Implementación**
   - Aplicar cambios mínimos y coherentes con los patrones existentes.
   - Mantener tipos estrictos, contratos explícitos y compatibilidad hacia atrás cuando sea razonable.
   - Antes de finalizar, refactorizar el código afectado para preservar modularidad y evitar monolitos.
4. **Verificación**
   - Ejecutar la prueba más pequeña que cubra el cambio y luego los comandos globales pertinentes.
   - No declarar terminado sin evidencia de tests, typecheck/build o explicación documentada de por qué no aplica.
   - Crear `specs/features/<id>-<slug>/execution.md` con cambios, comandos, resultados, refactorización y riesgos pendientes.
   - Actualizar `README.md` cuando cambien configuración, capacidades, arquitectura, despliegue o flujo operativo.
   - Actualizar `MEMORY.md` cuando cambie el resumen técnico, arquitectura, stack, pruebas, CI/CD, capacidades o riesgos conocidos.

No inventar requisitos, comportamientos ni resultados de pruebas. Si una decisión no puede verificarse en el código o documentación, señalarla como supuesto y pedir confirmación.

## Reglas de arquitectura

### Backend

- Mantener la separación por dominio en `apps/backend/src/modules/<dominio>`.
- Usar `controllers` para HTTP, `services` para orquestación, `domain`/`helpers` para lógica pura y `schemas`/DTOs para contratos.
- La fachada `<dominio>.service.ts` debe seguir delegando a servicios especializados; no acumular lógica nueva sin necesidad.
- Toda operación que lea o modifique datos de tenant debe resolver `companyId` mediante los helpers de `common/helpers/tenant.helper.ts`.
- Aplicar `applyTenantFilter` o el filtro catálogo correspondiente en cada consulta. Nunca confiar solo en `X-Company-Id` o en el frontend.
- Los roles se verifican con guards/decoradores existentes. Toda operación privilegiada debe tener cobertura de autorización.
- Las operaciones financieras, de stock, caja, descuentos de un solo uso y anulaciones deben usar transacciones MongoDB cuando alteren múltiples documentos.
- La venta POS debe conservar idempotencia por clave. Los cambios de índice o clave deben incluir migración/compatibilidad y pruebas.
- Mantener la doble defensa: validación Zod en API y `$jsonSchema`/índices DB-First.
- Si cambia un esquema MongoDB, actualizar junto:
  - esquema Mongoose;
  - `$jsonSchema` de `database/json-schemas`;
  - índices de `database/indexes`;
  - migración/provisionamiento si aplica;
  - pruebas del dominio.
- Los errores deben usar el contrato central `{ success: false, error: { code, message, details, requestId, timestamp, path } }`.
- No exponer secretos, certificados, tokens, hashes o información interna en respuestas/logs.
- Usar `Logger` y códigos de error explícitos. No introducir `catch` vacío ni fallbacks que conviertan errores reales en éxito.
- Las integraciones AFIP/ARCA y Mercado Pago deben ser tolerantes a fallos externos sin comprometer la transacción principal; documentar el estado pendiente/reintentable.

### Frontend

- Mantener componentes por dominio bajo `apps/mobile/src/modules/<dominio>` y servicios HTTP bajo `apps/mobile/src/services/api`.
- Las vistas orquestadoras deben permanecer ligeras; extraer componentes, hooks y utilidades cuando crezcan.
- Usar `request<T>` para llamadas API. No duplicar manejo de autenticación, refresh o timeout.
- Mantener el contrato de errores con `parseApiError`; no mostrar mensajes técnicos crudos al usuario.
- La PWA debe seguir siendo usable en móvil y escritorio. Validar estados de carga, vacío, error, offline y permisos por rol.
- La cola offline es crítica: preservar idempotencia, persistencia IndexedDB y reintentos. Los cambios deben cubrir sincronización, duplicados y recuperación ante red intermitente.
- Mantener el flujo de branding y tenant switch sin filtrar datos de otro tenant.
- No guardar secretos en `VITE_*`; toda variable VITE es pública.

### Agente Python

- `apps/agent` es experimental hasta que se incluya explícitamente en el monorepo raíz.
- Antes de incorporar el agente a CI/producto:
  - definir contrato y responsabilidades;
  - añadir tests y lint/typecheck;
  - integrar scripts raíz;
  - definir manejo seguro de API keys;
  - documentar despliegue y límites operativos.
- No usar el `.venv` local ni artefactos generados como fuente de verdad.

## Convenciones

- Idioma del producto y documentación: español.
- Código y nombres técnicos: inglés, salvo conceptos de dominio ya establecidos.
- TypeScript estricto. No usar `any` salvo necesidad justificada y temporal.
- Evitar casts invasivos; preferir guards, tipos derivados y helpers existentes.
- Mantener importaciones relativas coherentes con el módulo actual.
- No modificar archivos generados (`dist`, `coverage`, `node_modules`, `.venv`, `*.tsbuildinfo`) ni archivos locales `.env`, certificados o claves.
- No agregar dependencias sin justificar su necesidad y actualizar el lockfile correspondiente.
- No cambiar formatos de API, monedas, impuestos, estados o identificadores sin especificación y prueba de compatibilidad.
- Las cantidades monetarias se representan en centavos en backend y se convierten en frontend; no mezclar unidades.
- Las fechas y timestamps deben ser explícitos y serializables; no depender de timezone implícito.

## Pruebas y comandos

Desde la raíz:

```powershell
npm test
npm run typecheck
npm run build
```

Comandos focalizados:

```powershell
npm --prefix apps/backend run test:ci
npm --prefix apps/backend run typecheck
npm --prefix apps/backend run build
npm --prefix apps/mobile test
npm --prefix apps/mobile run typecheck
npm --prefix apps/mobile run build
```

Para cambios backend, añadir o actualizar `*.spec.ts` junto al dominio. Para cambios frontend, ampliar `apps/mobile/src/__tests__/pos-and-offline.test.ts` o introducir un runner de pruebas adecuado. Las pruebas deben cubrir el comportamiento nuevo y sus casos límite, no solo implementación.

## Seguridad y datos

- Nunca commitear `.env`, claves privadas, certificados, credenciales o datos reales de clientes.
- Usar `.env.example` para variables nuevas, sin valores secretos.
- Los secretos de integración deben cifrarse/almacenarse conforme al diseño existente.
- Mantener autorización server-side aunque el frontend oculte controles.
- Tratar PII (clientes, CUIT, email, teléfonos) como datos sensibles.
- Proteger webhooks mediante firma, idempotencia y validación de origen.
- No usar secretos JWT de desarrollo como fallback en producción.
- Antes de cambios de seguridad, identificar amenaza, actor, activo protegido y mitigación.

## Criterios de aceptación de una tarea

- La especificación contiene criterios medibles.
- Existe la carpeta `specs/features/<id>-<slug>/` con `spec.md`, `plan.md` y `execution.md`.
- La implementación respeta tenancy, autorización, transacciones e idempotencia aplicables.
- El código afectado fue refactorizado para mantener responsabilidades claras y modularidad.
- No se introducen secretos ni artefactos locales.
- Los tests focalizados pasan.
- `npm run typecheck` y `npm run build` pasan cuando el cambio afecta código ejecutable.
- Los cambios de API incluyen actualización de DTO/OpenAPI y frontend consumidor.
- Los cambios de persistencia incluyen actualización de esquema, índices y estrategia de despliegue.
- El resultado final describe qué cambió, qué se verificó y qué riesgos quedan abiertos.

## Prioridades ante conflictos

1. Seguridad, integridad financiera y aislamiento multi-tenant.
2. Consistencia de datos y idempotencia.
3. Compatibilidad de contratos y migraciones.
4. Calidad y cobertura.
5. Velocidad de entrega.