# Especificación: Pantalla de selección de empresas para el rol MASTER

## Contexto

Al iniciar sesión como MASTER, la app navega a `BIENVENIDO` y `HomeView` muestra únicamente dos tarjetas: «Gestión de Usuarios» y «Control Master». La selección de empresa (contexto multi-tenant) solo está disponible en el switcher de la barra superior, por lo que el usuario no puede elegir la empresa y entrar directamente en su configuración.

## Problema

Falta una pantalla de selección de empresas al ingresar como MASTER, sin ella el usuario no puede "entrar" directamente en la configuración de una empresa existente.

## Actor

- Usuario MASTER (rol de administración de sistema con visibilidad sobre todas las empresas).
- Operadores que usan la PWA para gestionar el contexto multi-tenant.

## Resultado esperado

Al iniciar sesión como MASTER y quedar en `BIENVENIDO`, la app muestra la lista de empresas con acciones para crear una empresa y actualizar el listado. Al abrir una empresa, se establece como empresa activa y se muestra una pantalla dedicada únicamente a la configuración de su marca (nombre comercial, razón social, eslogan y logo), sin la lista de otras empresas ni las pestañas globales de Control Master. También existe una opción «Vista Global (todas las empresas)» para operar sin tenant fijo.

## Requisitos funcionales

1. La pantalla obtiene la lista de empresas con `MasterApi.listCompanies(token)` (GET `/master/companies`) cuando el rol es MASTER.
2. Cada empresa se presenta con logo, nombre, razón social, CUIT, estado (`ACTIVE`/`SUSPENDED`), badges de integraciones (AFIP, Mercado Pago) y el indicador `PREDETERMINADA` si es la por defecto.
3. La empresa activa (persistente en `justi_master_active_company`) se resalta en la lista.
4. Al seleccionar una empresa:
   - se persiste con `setActiveCompanyId(companyId)`;
   - se emite el evento `justi:company-changed`;
   - se navega a `MASTER_COMPANY_SETTINGS`;
   - se muestra únicamente la configuración de marca de esa empresa y las peticiones posteriores incluyen el `X-Company-Id` seleccionado.
5. La opción «Vista Global (todas las empresas)» limpia el contexto activo (`setActiveCompanyId('')`) y navega a `MASTER_CONTROL` en la pestaña `EMPRESAS` sin tenant fijo.
6. La pantalla muestra estados de carga, error con reintento, lista vacía y mensaje cuando no hay empresas.
7. La rama MASTER de `HomeView` se elimina; los accesos a Usuarios y Control Master global siguen disponibles desde el menú lateral/drawer.
8. En la lista de empresas dentro de Control Master se agrega una acción «Configurar» por tarjeta que establece la empresa como activa y abre su pantalla dedicada de marca.
9. El formulario de branding (`useBrandingCustomizer`) se sincroniza cuando cambia el branding de la empresa seleccionada.
10. La pantalla inicial incluye «Nueva Empresa», que reutiliza el formulario existente; al crear, la empresa aparece en la lista sin navegar automáticamente.
11. La pantalla inicial incluye «Actualizar», que vuelve a solicitar la lista y muestra los estados de carga y error existentes.
12. Al abrir una empresa desde la pantalla inicial o usar «Configurar» en una tarjeta, se navega a una pantalla dedicada a su branding; hay una acción para volver al selector.

## Requisitos no funcionales

- TypeScript estricto; sin `any` sin justificación.
- Sin cambios de backend, DTOs ni contratos externos (se reutilizan endpoints y tipos existentes).
- Tenant isolation: el contexto de empresa se aplica vía `X-Company-Id` existente; no se expone información de otra empresa.
- Sin introducción de dependencias nuevas.
- Estados de carga, error y vacío explícitos.
- Accesibilidad: botones con nombre accesible, contrastes y navegación por teclado.
- Separación por dominio: vistas, hook y utilidades bajo `apps/mobile/src/modules/master/` y reutilización de hooks/servicios existentes (`useCompaniesManager`, `setActiveCompanyId`, `subscribeCompanyChange`, `MasterApi`).

## Restricciones, compatibilidad y datos afectados

- Clave de persistencia local: `justi_master_active_company` (constante `ACTIVE_COMPANY_STORAGE_KEY`).
- Evento: `justi:company-changed`.
- No cambian esquemas Mongo ni endpoints; no se modifican contratos de API.

## Casos límite y escenarios de error

- Lista vacía: mensaje «No hay empresas registradas» + acceso a Control Master global.
- Error al cargar empresas: mensaje de error + botón reintentar.
- Empresa suspendida: se lista; se puede seleccionar para revisar/reactivarla.
- Sin empresa guardada: se resalta la primera (o la predeterminada); no se auto-entra en ninguna.
- El branding tarda en cargar tras seleccionar: el formulario de branding se sincroniza cuando llega.
- API de listado de empresas cae: se muestra el estado de error, no se navega.

## Criterios de aceptación

- [x] Al iniciar como MASTER en `BIENVENIDO` se muestra la lista de empresas.
- [x] Seleccionar una empresa fija el contexto y navega a su configuración de marca dedicada.
- [x] La opción «Vista Global (todas las empresas)» limpia el contexto y navega sin tenant.
- [x] `HomeView` ya no muestra tarjetas para MASTER.
- [x] `CompanyCardItem` tiene acción «Configurar» que abre la vista dedicada de la empresa.
- [x] El formulario de branding se sincroniza con la empresa seleccionada.
- [x] La pantalla inicial ofrece «Nueva Empresa» y «Actualizar»; crear agrega la empresa al listado y actualizar vuelve a consultar la API.
- [x] La vista de una empresa muestra solo el formulario de marca y permite volver al selector.
- [x] `npm --prefix apps/mobile test`, `npm --prefix apps/mobile run typecheck` y `npm --prefix apps/mobile run build` pasan.
- [x] No hay cambios en backend ni lockfiles de dependencias.

## Supuestos

- «Configuración de la empresa» se interpreta como la pestaña «Empresas & Marca» de Control Master con la empresa seleccionada como contexto (decisión tomada en la revisión).
