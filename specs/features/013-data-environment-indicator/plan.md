# Plan: Indicador de entorno de datos

## Alcance incluido

- Añadir `DATA_ENVIRONMENT` como etiqueta explícita del backend, con respuesta segura `unknown` cuando no esté configurada.
- Exponer la etiqueta en `GET /api/v1/health`.
- Mostrar un badge de solo lectura, visible solo para MASTER, en la barra superior de la PWA con estados cargando, Sandbox, Producción, no configurado y no verificado.
- Documentar la separación de Sandbox y Producción usando servicios Render independientes y secretos por servicio.

## Alcance excluido

- Conmutación de MongoDB desde la app.
- Creación o modificación real de recursos Render, despliegues, servicios, secretos o conexiones.
- Cambios de schemas MongoDB, contratos de negocio o tenants.
- Cambios de topología Atlas o de datos tenant.

## Archivos previstos

- `apps/backend/.env.example`: ejemplo local de `DATA_ENVIRONMENT=sandbox`.
- `apps/backend/src/health.controller.ts`: incluir solo el valor permitido en respuesta.
- `apps/backend/src/health.controller.spec.ts`: probar los dos modos y el estado unknown.
- `apps/mobile/src/services/api/health.api.ts` y `services/api/index.ts`: consumir el contrato de health.
- `apps/mobile/src/components/navigation/EnvironmentStatusBadge.tsx`: insignia visual de solo lectura.
- `apps/mobile/src/components/navigation/JustiTopbar.tsx`: incluir el badge.
- `apps/mobile/src/utils/data-environment.ts` y `src/__tests__/environment-indicator.test.ts`: normalización testeable de respuestas.
- `apps/mobile/scripts/run-tests.mjs`: ejecutar la nueva prueba.
- `README.md`, `MEMORY.md` y esta carpeta SDD.

## Decisiones de implementación

- Usar `DATA_ENVIRONMENT` separado de `NODE_ENV`: ambos servicios Render pueden ejecutar Node en modo production, pero apuntar a bases distintas.
- No devolver `MONGODB_URI` ni inferir la etiqueta a partir del contenido de la URI.
- Ante valor ausente/inválido, presentar unknown; ante error de red, presentar no verificado.
- El badge consume `GET /health` por el cliente API existente y no usa tokens ni headers tenant para leer salud.
- Cada servicio backend Render recibe una URI privada diferente desde su configuración de entorno y su propio `DATA_ENVIRONMENT`; cada frontend apunta a la API del mismo entorno mediante `VITE_API_URL`.

## Estrategia de pruebas

- Backend: suite de `HealthController` verifica sandbox, production, unknown y que la respuesta expone únicamente la etiqueta definida.
- Mobile: test puro de la normalización del estado para valores válidos, inválidos y ausentes.
- Ejecutar `npm --prefix apps/backend run test:ci`, typecheck y build del backend; ejecutar test, typecheck y build del mobile.

## Riesgos y reversión

- Riesgo: una etiqueta correctamente configurada no prueba que el operador haya asignado el secreto Mongo correcto; documentar la comprobación conjunta del `DATA_ENVIRONMENT`, `MONGODB_URI` y health check antes de permitir escrituras.
- Los servicios ya desplegados sin `DATA_ENVIRONMENT` mostrarán un estado no configurado hasta que el operador lo establezca.
- Reversión: retirar el badge, la propiedad informativa del health check y `DATA_ENVIRONMENT`; no requiere migrar ni modificar datos.

## Dependencias

Ninguna.
