# Plan: Refactorización modular integral

## Estrategia

La refactorización será incremental por dominio. Cada fase tendrá una intervención acotada, pruebas focalizadas y validación antes de avanzar.

## Fase 1: Auditoría

### Objetivo

Establecer una línea base objetiva sin modificar comportamiento.

### Acciones

- Medir líneas y complejidad de archivos backend/mobile.
- Ejecutar TypeScript con detección de variables, parámetros y exports no usados.
- Identificar imports sin consumidores y dependencias circulares.
- Revisar módulos con múltiples responsabilidades.
- Clasificar hallazgos en:
  - eliminar con seguridad;
  - extraer;
  - mantener por compatibilidad;
  - investigar.

### Validación

- `npm run typecheck`
- `npm test`
- `npm run build`
- Análisis estático del repositorio.

## Fase 2: Backend

### Prioridad

1. Ventas y facturación.
2. Master y integraciones.
3. Tesorería.
4. Catálogo, CRM, inventario, usuarios y compañías.

### Acciones

- Mantener controladores como capa HTTP.
- Mantener fachadas como orquestadores ligeros.
- Extraer lógica pura a `domain` o `helpers`.
- Separar persistencia, consultas, transacciones y integraciones externas.
- Preservar transacciones ACID e idempotencia.
- Añadir o ampliar `*.spec.ts` por dominio.

## Fase 3: Frontend

### Prioridad

1. POS y checkout offline.
2. Master.
3. Tesorería.
4. CRM, productos, inventario y navegación.

### Acciones

- Mantener vistas orquestadoras ligeras.
- Extraer componentes, hooks y utilidades.
- Consolidar llamadas API en `services/api`.
- Mantener `request<T>`, `parseApiError`, tenant switch y branding.
- Preservar estados de carga, error, vacío, offline y permisos.
- Añadir pruebas de componentes/E2E para flujos críticos.

## Fase 4: Código muerto

- Eliminar solo símbolos sin consumidores comprobados.
- Revisar usos dinámicos, imports públicos y compatibilidad.
- Ejecutar búsquedas y compilación después de cada eliminación.

## Fase 5: Integración/E2E

- Venta POS completa.
- Pago y sincronización offline.
- Autenticación, refresh y tenant switch.
- Apertura/cierre de caja.
- Flujo de facturación/reintento.
- Acciones administrativas protegidas por rol.

## Archivos iniciales a revisar

- `apps/backend/src/modules/sales/`
- `apps/backend/src/modules/crm/`
- `apps/backend/src/modules/master/`
- `apps/backend/src/modules/master/services/webhooks.service.ts`
- `apps/backend/src/modules/master/services/webhook-delivery.service.ts`
- `apps/backend/src/modules/treasury/`
- `apps/mobile/src/modules/pos/`
- `apps/mobile/src/modules/master/`
- `apps/mobile/src/modules/treasury/`
- `apps/mobile/src/services/offline/`
- `apps/mobile/src/services/api/`

## Compatibilidad y riesgos

- Cambios internos no deben alterar DTOs, endpoints, estados ni persistencia.
- Los índices y schemas no deben cambiar sin especificación separada.
- Los cambios de venta requieren pruebas de concurrencia, replay y rollback.
- Los cambios offline requieren pruebas de duplicados, red intermitente y recuperación.
- Los cambios visuales requieren validación móvil y escritorio.

## Validación por fase

```powershell
npm --prefix apps/backend run test:ci
npm --prefix apps/backend run typecheck
npm --prefix apps/backend run build
npm --prefix apps/mobile test
npm --prefix apps/mobile run typecheck
npm --prefix apps/mobile run build
```

Validación global al finalizar:

```powershell
npm test
npm run typecheck
npm run build
```

## README

Actualizar cuando la nueva separación interna cambie el mapa arquitectónico descrito en README, además de cuando cambien comandos, configuración o flujo operativo.
