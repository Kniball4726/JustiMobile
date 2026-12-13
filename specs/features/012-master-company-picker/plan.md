# Plan: Pantalla de selección de empresas para el rol MASTER

## Alcance incluido

- Nueva pantalla de selección de empresas para el inicio (`BIENVENIDO`) del rol MASTER.
- Botones «Nueva Empresa» y «Actualizar» en el selector, reutilizando el modal y las operaciones existentes.
- Pantalla dedicada de configuración de marca de la empresa seleccionada, sin el listado global ni otras pestañas.
- Opción «Vista Global (todas las empresas)».
- Acción «Configurar» en las tarjetas de Control Master, con navegación a la pantalla dedicada.
- Sincronización del formulario de branding con la empresa seleccionada.

## Alcance excluido

- Edición de datos de empresas existentes (formulario de editar nombre/CUIT/legal) — fuera del alcance actual.
- Cambios de backend, endpoints o contratos de API.
- Refactor global del módulo master.

## Archivos y módulos afectados

- `apps/mobile/src/modules/master/MasterCompanyPickerView.tsx` (añadir acciones de creación y actualización).
- `apps/mobile/src/modules/master/MasterCompanySettingsView.tsx` (nuevo).
- `apps/mobile/src/modules/master/hooks/useCompaniesManager.ts` (reutilizar su carga, actualización, creación y estado del modal desde el selector).
- `apps/mobile/src/modules/master/domain/company-picker.ts` (nuevo; helper puro de orden/estructura de la lista).
- `apps/mobile/src/modules/home/HomeView.tsx` (eliminar rama MASTER y imports muertos).
- `apps/mobile/src/components/layout/AppScreenRouter.tsx` (renderizar `MasterCompanyPickerView` para MASTER en `BIENVENIDO`).
- `apps/mobile/src/types/navigation.types.ts` y `apps/mobile/src/hooks/useAppNavigation.ts` (registrar la ruta de configuración dedicada).
- `apps/mobile/src/modules/master/components/CompanyCardItem.tsx`, `CompaniesManagerCard.tsx`, `CompaniesTab.tsx` y `MasterControlView.tsx` (pasar navegación de «Configurar»).
- `apps/mobile/src/modules/master/hooks/useBrandingCustomizer.ts` (sincronización con el branding de la empresa seleccionada).
- `apps/mobile/scripts/run-tests.mjs` (ejecutar también el nuevo test del helper).
- `apps/mobile/src/__tests__/master-company-picker.test.ts` (nuevo).
- `specs/features/012-master-company-picker/*`.
- `MEMORY.md` (resumen de la feature).
- `README.md` (sección Frontend Modular: nueva vista `MasterCompanyPickerView.tsx`).

## Decisiones de implementación

- Reutilizar `useCompaniesManager` en el selector para compartir el listado, la actualización, la creación y el formulario existente, sin duplicar la carga de empresas.
- La selección llama a `setActiveCompanyId(companyId)` y navega a `MASTER_COMPANY_SETTINGS`; el evento existente actualiza el branding y el contexto tenant.
- La acción «Configurar» de las tarjetas de Control Master usa el mismo flujo de selección y abre la pantalla dedicada.
- La nueva pantalla dedica su contenido al `BrandingCustomizerCard` y ofrece volver a `BIENVENIDO`.
- La lista de empresas se pinta con una tarjeta presentacional propia (`CompanyPickerCard`) para no cargar las acciones de administración (suspender, pausar POS, crear empresa) en la pantalla de ingreso.
- El orden de la lista: por defecto, luego activas, luego suspendidas; dentro del mismo grupo por nombre.
- «Vista Global» llama `setActiveCompanyId('')` y navega sin cambiar la pestaña `EMPRESAS`.

## Cambios de API, DTO, persistencia, índice, migración ni configuración

No hay cambios de API, DTO, OpenAPI, persistencia ni configuración. Se reutilizan endpoints y tipos existentes.

## Estrategia de tenancy, autorización, transacciones e idempotencia

- El rol MASTER ya tiene autorización server-side sobre `GET /master/companies`.
- El contexto de empresa se aplica vía `X-Company-Id` (header existente en `services/api/client.ts`).
- No hay escrituras nuevas en esta fase; las acciones existentes conservan idempotencia y transacciones.

## Estrategia de modularidad y refactorización

- Vista orquestadora ligera (`MasterCompanyPickerView`) que delega en un hook y componentes de presentación.
- Lógica de ordenación extraída a `domain/company-picker.ts` como función pura (testeable sin React).
- `HomeView` se reduce a los roles CASHIER/CRM; se eliminan imports muertos.
- Se conservan los patrones existentes de estado de carga/error/vacío y de navegación por hash (`useAppNavigation`).

## Pruebas focalizadas

- `apps/mobile/src/__tests__/master-company-picker.test.ts`: orden y selección de empresas (predeterminada primero, activas antes que suspendidas, luego nombre; lista vacía).
- El runner `apps/mobile/scripts/run-tests.mjs` debe construir y ejecutar ambos archivos de test.

## Validaciones globales

```powershell
npm --prefix apps/mobile test
npm --prefix apps/mobile run typecheck
npm --prefix apps/mobile run build
```

## Riesgos, compatibilidad y reversión

- Riesgo: el formulario de branding puede quedar desincronizado si se selecciona una empresa mientras el branding aún no carga; se mitiga sincronizando `useBrandingCustomizer` cuando cambia `branding.companyId`.
- Riesgo: la ruta dedicada debe permanecer restringida al rol MASTER; `AppScreenRouter` la renderiza únicamente para ese rol.
- Riesgo: eliminar la rama MASTER de `HomeView` puede quitar accesos si el menú lateral no los expone; se verifica que `NavigationDrawer` incluya «Gestión de Usuarios» y los ítems del dropdown master.
- Reversión: se puede restaurar la rama MASTER de `HomeView` si se decide mantener los accesos como tarjetas.

## Dependencias nuevas

Ninguna.
