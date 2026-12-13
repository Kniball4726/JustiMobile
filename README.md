# JustiMobile — SaaS Multi-Tenant POS & CRM (DB-First & Mobile-First)

Plataforma integral **White-Label SaaS Multi-Tenant** de **Punto de Venta (POS)** con **CRM de Fidelización, Tesorería Multicanal y Facturación Electrónica Fiscal AFIP / ARCA**, construida con arquitectura modular desacoplada de alto rendimiento:
- **Backend API**: **NestJS v11 + Fastify 5 + Mongoose 9 + Zod 4 + MongoDB Atlas** (DB-First `$jsonSchema`, ACID Transactions, Aislamiento Multi-Tenant por `companyId`).
- **Cliente Mobile/Desktop**: **React 18 + Vite 8 + TailwindCSS + PWA** (Mobile-first responsive `< md` y desktop `>= md`, Personalización dinámica de Marca y Branding).

---

## 1. Arquitectura y Modularidad del Sistema

El proyecto implementa el patrón de diseño **Fachada (Facade)**, el **Principio de Responsabilidad Única (SRP)** y separación estricta de dominios en backend y frontend:

### Backend Modular (`apps/backend/src/modules/`)
- **Empresas & Multi-Tenant (`companies/`)**:
  - `companies.service.ts`: Alta, configuración y suspensión de empresas tenant. Aislamiento de configuración fiscal y pasarelas por empresa.
  - Personalización de identidad de marca (Branding): Nombre comercial, Razón Social Legal, CUIT con validación oficial Módulo 11, logotipos vectoriales SVG/PNG y colores corporativos.
  - `companies.controller.ts`: Endpoints públicos de branding (`GET /api/v1/companies/public/branding`) y endpoints de administración master.
- **Control Maestro & Seguridad (`master/`)**:
  - `services/mercadopago-master.service.ts`: Integración Zero-Knowledge de credenciales Mercado Pago segregadas por empresa (`companyId`).
  - `services/afip-master.service.ts`: Administración exclusiva de CUIT, puntos de venta y certificados digitales X.509 segregados por empresa (`companyId`).
  - `services/settings.service.ts`: Parámetros globales y Kill-Switch de invalidación masiva de sesiones activas.
  - `services/api-keys.service.ts`: Claves API externas con almacenamiento criptográfico Zero-Knowledge (hash SHA-256) y scopes de acceso.
  - `services/audit.service.ts`: Bitácora inmutable de auditoría forense (`audit_logs`).
  - `services/webhook-delivery.service.ts`: Firma HMAC-SHA256, envío HTTP y reintentos; separado de la administración de webhooks.
- **Facturación Electrónica AFIP / ARCA (`afip/`)**:
  - `afip.constants.ts`: Endpoints oficiales de Homologación y Producción (WSAA y WSFEv1), códigos de comprobantes (Factura A, B, C) y documentos.
  - `domain/afip-cuit.validator.ts`: Validador de dominio con algoritmo Módulo 11 oficial para CUIT argentino.
  - `domain/afip-amounts.calculator.ts`: Desglose fiscal de importes (`ImpNeto`, `ImpIVA`, `AlicIva`) y `CondicionIVAReceptorId` (RG 5616).
  - `domain/afip-qr.generator.ts`: Generador normativo de código QR en Base64 según RG AFIP 4291/2018.
  - `services/afip-wsaa.service.ts`: Autenticación SOAP `loginCms` con firma CMS/PKCS#7 (`node-forge`) y caché persistente de Ticket de Acceso (TA).
  - `services/afip-wsfe.service.ts`: Cliente SOAP para `FEDummy`, `FECompUltimoAutorizado` y `FECAESolicitar` (emisión real de CAE).
  - `services/afip-invoice.service.ts`: Orquestador de emisión idempotente con CAE real, QR normativo e integración post-transacción en ventas (`POST /api/v1/sales/:id/afip/emit` para reintentos).
- **Ventas (`sales/`)**:
  - `services/sales-pricing.service.ts`: Cotización en tiempo real, validación de stock, IVA y descuentos por ítem o CRM.
  - `services/sales-transaction.service.ts`: Cobro ACID atómico, Kardex de inventario, consumo de descuento de un solo uso y anulación (`cancelSale`) con reversión transaccional y balance de caja.
  - `services/sales-query.service.ts`: Búsqueda de comprobantes con aislamiento estricto por rol (`CASHIER` ve solo sus ventas; `ADMIN`/`MASTER` auditoría global).
  - `services/sales-bi.service.ts`: Métricas de negocio, ticket promedio, mix de medios de pago y comparativa entre sucursales.
  - `sales.service.ts`: Fachada delegatoria unificada compatible con DI y tests unitarios.
- **Tesorería (`treasury/`)**:
  - `services/treasury-registers.service.ts`: Ciclo de vida de cajas (`Ventas Sucursal` y `Caja Consolidada`), validaciones anti-duplicidad y ajuste de balance transaccional ACID.
  - `services/treasury-operations.service.ts`: Movimientos extraordinarios de efectivo, transferencias y gastos de mostrador.
  - `services/treasury-summary.service.ts`: Arqueo contable, conciliación de formas de pago (Efectivo, Tarjetas, QR MP, QR Sport Club, Canje) y cálculo de diferencias en efectivo.
  - `treasury.service.ts`: Fachada orquestadora de tesorería.
- **Catálogo (`catalog/`)**:
  - Sincronización delta (`GET /api/v1/catalog/sync`), buscador de código de barras físico (EAN-13/GTIN-14) y fallback a SKU numérico corto.
- **CRM (`crm/`)**:
  - Alta ultrarrápida de clientes (`fullName`, `email`, `discountPercentage`), asignación automática de fecha/hora y consumo atómico de 1 solo uso en POS.
  - `services/crm-query.service.ts`: consultas de búsqueda POS y detalle de cliente aisladas de la orquestación de escrituras.
- **Filtro Global de Excepciones (`common/filters/all-exceptions.filter.ts`)**:
  - Intercepción centralizada de errores Mongo (`E11000`, `$jsonSchema`), validaciones Zod, fallos HTTP y excepciones no controladas con payload estandarizado `{ success: false, error: { code, message, details, timestamp, path } }`.

### Frontend Modular (`apps/mobile/src/modules/`)
Cada módulo se organiza en vistas orquestadoras ligeras (< 250 líneas) y subcomponentes especializados:
- `master/`:
  - `MasterControlView.tsx`: Vista orquestadora dividida en pestañas temáticas (`CompaniesTab`, `IntegrationsTab`, `SecurityTab`, `AuditTab`).
  - `MasterCompanyPickerView.tsx`: Pantalla inicial MASTER para listar, actualizar y crear empresas; permite seleccionar una empresa.
  - `MasterCompanySettingsView.tsx`: Pantalla dedicada a configurar la identidad visual de la empresa seleccionada.
  - `components/CompaniesTab.tsx`: Gestión multi-empresa, cambio de branding, razón social y logotipos.
  - `components/IntegrationsTab.tsx`: Configuración contextual por empresa de Mercado Pago y AFIP / ARCA.
  - `components/SecurityTab.tsx`: Control de contingencia (Kill-Switch) y gestión de API Keys con scopes.
  - `components/AuditTab.tsx`: Registro inmutable de eventos de auditoría administrativa.
- `pos/components/`: `PosCustomerHeader`, `PosCartTable`, `PosPaymentSection`, `PosReceiptAlert`.
- `pos/hooks/usePosPaymentState.ts`: estado y acciones de pago único/combinado.
- `pos/utils/pos-checkout-payload.ts`: construcción aislada de payloads de venta, pagos y recibos.
- `master/hooks/useMasterWebhooks.ts`: estado y operaciones de webhooks separado de la configuración global y API keys.
- `home/components/`: `HomeTile` (tarjeta con estado bloqueado "Requiere Caja") y `CajaControlCard` (abrir / cerrar caja del cajero).
- Las pantallas se cargan bajo demanda con `React.lazy` + `Suspense` (code-splitting en `App.tsx`).
- `treasury/components/`: `CajasListTab`, `AbrirCajaTab`, `OperacionCajaTab`, `NuevoGastoTab`, `ArqueoCierreModal`.
- `products/components/`: `ProductFilterBar`, `ProductList`, `ProductQuickPriceModal`, `ProductFormModal`.
- `crm/components/`: `CustomerFilterBar`, `CustomerList`, `CustomerModal`, `CrmReportModal`.
- `utils/error-handler.ts`: Parser uniforme de errores API (`parseApiError`) para Axios, red, sesión y contratos REST.
- `context/BrandingContext.tsx`: Proveedor global de marca con caché local y reactividad ante cambios del servidor.

### Isolation multitenant

El backend mantiene aislamiento lógico por `companyId` con defensa de servicio y contexto por request:

- El JWT/API key determina el tenant efectivo; `X-Company-Id` solo permite selección a usuarios MASTER después de validar la empresa.
- Los filtros multi-tenant se aplican en consultas de negocio, auditoría, API keys y webhooks.
- Las operaciones de actualización o eliminación de webhooks usan `_id + companyId`.
- Los índices sensibles usan claves compuestas con `companyId` para usuarios y ventas.
- Los secretos nuevos de integraciones y webhooks se cifran con contexto por empresa, con compatibilidad para secretos heredados.

---

## 2. Puesta en Marcha Rápida

### 2.1. Backend API
1. Configurar `apps/backend/.env` con tu clúster de **MongoDB Atlas**:
   ```env
   MONGODB_URI=mongodb+srv://<usuario>:<password>@cluster.mongodb.net/ventas_pos?retryWrites=true&w=majority
   JWT_ACCESS_SECRET=<cadena-aleatoria-de-32+-caracteres>
    JWT_REFRESH_SECRET=<otra-cadena-aleatoria-de-32+-caracteres>
    # Contraseñas de usuarios semilla (opcionales; ver apps/backend/.env.example)
    SEED_MASTER_PASSWORD=<define-tu-clave>
    SEED_ADMIN_PASSWORD=<define-tu-clave>
    SEED_CRM_PASSWORD=<define-tu-clave>
    SEED_CASHIER_PASSWORD=<define-tu-clave>
   PORT=3000
   ```
2. Aprovisionar colecciones, `$jsonSchema`, índices y datos semilla:
   ```bash
   cd apps/backend
   npm run db:seed
   ```
3. Iniciar servidor en desarrollo (desde la raíz o desde la carpeta):
   ```bash
   npm run dev:backend
   # o bien: cd apps/backend && npm run start:dev
   ```
   *Documentación interactiva Swagger / OpenAPI disponible en:* `http://localhost:3000/docs`

### 2.2. Cliente Móvil / Desktop (PWA)
1. Instalar dependencias e iniciar servidor Vite:
   ```bash
   npm run dev:mobile
   # o bien: cd apps/mobile && npm run dev
   ```
   *Acceso web local en:* `http://localhost:5173`

---

## 3. Usuarios de Prueba y Permisos por Rol

| Rol | Correo | Permisos Principales |
| :--- | :--- | :--- |
| **`MASTER`** | `glrd4726ml@gmail.com` | **Superusuario**: Control universal, facturación AFIP, pasarela Mercado Pago, API Keys externas, Kill-Switch y Auditoría. |
| **`ADMIN`** | `admin@justimobile.com` | Supervisión general, modificación de precios de catálogo, alta de operadores, asignación de sucursal, auditoría de ventas y cierre directo de cajas. |
| **`CRM`** | `gregory@justimobile.com` | Registro de clientes, asignación de descuentos de 1 solo uso, informes de fidelización y exportación Excel. |
| **`CASHIER`** | `daniel@justimobile.com` | Venta en mostrador, escáner de código de barras/cámara, cobro multicanal, apertura/cierre de turno y arqueo de caja. |

> Las contraseñas **no** se documentan aquí. Se definen con las variables `SEED_*_PASSWORD` (`apps/backend/.env`, o el dashboard de Render). Si no se definen, los usuarios existentes conservan su clave y los nuevos reciben una contraseña temporal aleatoria que se imprime **una sola vez** en el log del seed.

---

## 4. Pruebas y Calidad de Código

El proyecto cuenta con pruebas unitarias automatizadas que garantizan la integridad de la arquitectura multi-tenant, transaccionalidad ACID, blindaje contra fuerza bruta, pasarela Mercado Pago segregada por empresa, facturación fiscal AFIP / ARCA e Inteligencia de Negocios (BI):

```bash
npm run test:backend
# o desde la raíz: npm test
```

---

## 6. CI/CD y despliegue

El workflow `.github/workflows/ci.yml` verifica backend y PWA en cada push y pull request hacia `main`, `master` y `develop`. Cada job ejecuta instalacion limpia, typecheck, tests, build y audit de dependencias de produccion.

El workflow `.github/workflows/deploy-render.yml` es manual. Para habilitarlo:

1. Crear el deploy hook del servicio API de Render.
2. Guardarlo en GitHub como `RENDER_DEPLOY_HOOK_PRODUCTION`.
3. Configurar el GitHub Environment `production`, preferentemente con aprobadores.
4. Ejecutar manualmente «Deploy to Render» y escribir `DEPLOY` como confirmacion.

El despliegue manual no reemplaza ni desactiva el Auto Deploy de Render. Si ya esta habilitado en el dashboard, confirme en Render si se desea mantenerlo, deshabilitarlo o reservarlo solo para staging.

En producción no se ejecutan seeds al arrancar:

```env
DB_AUTO_PROVISION=false
DB_AUTO_SEED=false
```

El arranque de producción rechaza `DB_AUTO_PROVISION=true`. Los cambios de schemas e índices se ejecutan mediante `db:provision` después de validar Sandbox; el comando de producción requiere `DATA_ENVIRONMENT=production` y `--confirm-production`. No almacenar contraseñas reales en archivos versionados.

### Separar Sandbox y Producción en Render

La aplicación no permite cambiar de base MongoDB desde el navegador. Para mantener los datos separados:

1. El blueprint [`render.yaml`](./render.yaml) declara dos servicios Web independientes: `justimobile-pos-api-sandbox` y `justimobile-pos-api-production`. Revísalo antes de sincronizarlo con Render para evitar cambios inesperados a servicios existentes.
2. Crear proyectos/clústeres Atlas separados para Sandbox y Producción. En el dashboard de cada servicio Render, guardar el `MONGODB_URI` correspondiente como secreto y confirmar `DATA_ENVIRONMENT` (`sandbox` o `production`). Nunca reutilizar la URI del otro entorno.
3. Configurar cada frontend con su `VITE_API_URL` apuntando al backend del mismo entorno. `VITE_API_URL` es pública; nunca incluir credenciales MongoDB en variables `VITE_*`.
4. Antes de operar, consultar `/api/v1/health` y comprobar que `dataEnvironment` coincide con el entorno esperado. La barra superior del usuario MASTER muestra esa etiqueta; si falta o falla la consulta, indica que el entorno no está configurado o verificado.

`DATA_ENVIRONMENT` es una etiqueta declarada por el despliegue, no una inspección automática del nombre de la base. El indicador evita asumir un entorno, pero el operador debe asociar cuidadosamente cada servicio con su propio secreto `MONGODB_URI`. No cambiar el secreto de un servicio en vivo para alternar entornos.

### Backups y recuperación de Atlas

Objetivos aprobados para la operación:

- Retención: 7 días.
- RPO: como máximo 1 hora.
- RTO: como máximo 4 horas.

Antes de habilitar Producción, confirma que el tier y la configuración vigentes de Atlas admitan estos objetivos y su costo. Configura los backups en el proyecto/clúster de Producción y ejecuta una restauración de prueba a un clúster aislado, nunca sobre Producción. Registra fecha, origen del backup, duración, verificación de consistencia y resultado; no declares recuperación validada hasta que la prueba cumpla el RPO/RTO.

El blueprint mantiene `DB_AUTO_PROVISION=false` y `DB_AUTO_SEED=false` en ambos servicios. El cambio de schema/índices se realiza en una ventana controlada: backup, ejecución en Sandbox, verificación, aprobación y luego ejecución confirmada en Producción. El health check no verifica la topología real ni la retención del backup.

---

## 5. Documentación y Manuales Oficiales por Rol

En la carpeta [`docs/`](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/) se encuentran disponibles los manuales operativos detallados en formato Markdown y PDF:
- [**Manual de Conexión a la API de AFIP / ARCA**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/MANUAL_CONEXION_AFIP.md) (`docs/MANUAL_CONEXION_AFIP.pdf`): Guía paso a paso para obtención de certificados X.509 con OpenSSL, delegación de servicios en ARCA, alta de punto de venta electrónico y emisión fiscal con CAE y código QR normativo.
- [**Manual de Activación de Cobros con QR**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/MANUAL_ACTIVACION_COBRO_QR.md) (`docs/MANUAL_ACTIVACION_COBRO_QR.pdf`): Activación de Mercado Pago Developers, carga de credenciales Master y cobro interoperable en mostrador.
- [**Manual del Administrador**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/MANUAL_ADMIN.md) (`docs/MANUAL_ADMIN.pdf`): Gestión de precios, control de sucursales y supervisión de cajas.
- [**Manual del Cajero / Vendedor**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/MANUAL_CAJERO.md) (`docs/MANUAL_CAJERO.pdf`): Flujo completo de turno, escaneo, cobro y arqueo de cierre.
- [**Manual de Operador CRM**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/MANUAL_CRM.md) (`docs/MANUAL_CRM.pdf`): Fidelización y descuentos de un solo uso.
- [**Manual del Usuario Master**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/MANUAL_MASTER.md) (`docs/MANUAL_MASTER.pdf`): Configuración global, kill-switch y API Keys.
- [**Manual del Programador**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/MANUAL_PROGRAMADOR.md) (`docs/MANUAL_PROGRAMADOR.pdf`): Arquitectura de software, transacciones ACID, endpoints y despliegue en Render.
- [**Informe de Pruebas y Análisis de Fallas**](file:///c:/Users/glrd4/Desktop/Trabajo/JustiMobile/docs/ANALISIS_PRUEBAS_Y_FALLAS.md) (`docs/ANALISIS_PRUEBAS_Y_FALLAS.pdf`): Matriz de riesgos y cobertura de testing.
