# Manual del Programador — Arquitectura, API y Despliegue
**Sistema JustiMobile POS & CRM**  
*Plataforma SaaS Multi-Tenant — Arquitectura de Software, API y Despliegue*

---

## 1. Visión General de la Arquitectura

JustiMobile está diseñado como una solución de punto de venta (POS) y fidelización (CRM) desacoplada en dos capas independientes, siguiendo el **Principio de Responsabilidad Única (SRP)** y el patrón **Fachada (Facade)**:
* **Backend API**: Construido con **NestJS v10** sobre el motor **Fastify** (Mobile-First, compresión Gzip/Deflate y baja latencia).
* **Base de Datos**: **MongoDB Atlas** utilizando el patrón **DB-First** con validación formal mediante esquemas nativos `$jsonSchema`, índices B-Tree optimizados y transacciones distribuidas con garantía **ACID**.
* **Frontend Cliente**: Single Page Application (SPA / PWA) en **React 18 + Vite 5 + TailwindCSS + Lucide Icons**, organizada en vistas delgadas (< 300 líneas) que delegan en subcomponentes especializados.

---

## 2. Pila Tecnológica y Dependencias

### Backend (`backend/`)
* **Framework**: NestJS 10.x con `@nestjs/platform-fastify`.
* **Motor HTTP**: Fastify con `@fastify/compress`, `@fastify/helmet` y `@fastify/static`.
* **ORM / ODM**: Mongoose 8.x + MongoDB Native Driver 6.x.
* **Validación**: Zod con `nestjs-zod`.
* **Seguridad & Auth**: Passport JWT, BcryptJS, Rate Limiting (anti-fuerza bruta en login).
* **Documentación**: Swagger OpenAPI en `/api/v1` con soporte Bearer Token y ApiKey.

### Frontend (`mobile/`)
* **Core**: React 18.3, ReactDOM 18.3, TypeScript 5.6.
* **Bundler**: Vite 5.4 con plugin React y PWA manifest.
* **Estilos**: TailwindCSS 3.4 con diseño Justi POS (`#4E8EC2`, `#1B5E91`, `#DCEAF7`, `#F7FBFF`).
* **Iconografía**: `lucide-react`.

---

## 3. Modularidad y Estructura del Código

### 3.1. Arquitectura Modular del Backend (`backend/src/modules/`)

```
backend/src/modules/
├── sales/
│   ├── services/
│   │   ├── sales-pricing.service.ts       # Cotización, IVA y validación de stock
│   │   ├── sales-transaction.service.ts   # Transacciones ACID de cobro y anulación
│   │   └── sales-query.service.ts         # Búsqueda de tickets y aislamiento por rol
│   ├── domain/sale-pricing.calculator.ts  # Aritmética pura en centavos
│   ├── sales.service.ts                   # Fachada orquestadora unificada
│   ├── sales.controller.ts                # Endpoints REST
│   └── sales.module.ts
├── treasury/
│   ├── services/
│   │   ├── treasury-registers.service.ts  # Ciclo de vida y saldos de cajas
│   │   ├── treasury-operations.service.ts # Egresos, gastos y transferencias
│   │   └── treasury-summary.service.ts    # Arqueo contable y desglose de pagos
│   ├── treasury.service.ts                # Fachada orquestadora
│   ├── treasury.controller.ts             # Endpoints REST
│   └── treasury.module.ts
├── catalog/
│   ├── services/                          # Categories, Products y CatalogSync
│   └── catalog.service.ts
├── crm/
│   └── crm.service.ts
└── master/
    ├── services/                          # Audit, Settings, ApiKeys y Webhooks
    └── master.service.ts
```

### 3.2. Arquitectura Modular del Frontend (`mobile/src/modules/`)

```
mobile/src/modules/
├── pos/
│   ├── components/
│   │   ├── PosCustomerHeader.tsx     # Buscador CRM, comprobante, sucursal
│   │   ├── PosCartTable.tsx          # Tabla 13 cols, tarjetas móvil, descuentos
│   │   ├── PosPaymentSection.tsx     # Formas de pago, planes cuotas, cobro
│   │   └── PosReceiptAlert.tsx       # Alerta de comprobante emitido
│   └── NuevaVentaView.tsx            # Vista orquestadora principal
├── treasury/
│   ├── components/
│   │   ├── CajasListTab.tsx          # Listado con filtros interactivos
│   │   ├── AbrirCajaTab.tsx          # Formulario de apertura
│   │   ├── OperacionCajaTab.tsx      # Ingresos/Egresos extraordinarios
│   │   ├── NuevoGastoTab.tsx         # Registro de gastos
│   │   └── ArqueoCierreModal.tsx     # Modal de arqueo y conciliación física
│   └── TesoreriaView.tsx             # Vista orquestadora de tesorería
├── products/
│   ├── components/
│   │   ├── ProductFilterBar.tsx      # Barra de búsqueda y categorías
│   │   ├── ProductList.tsx           # Tabla desktop y tarjetas móviles
│   │   ├── ProductQuickPriceModal.tsx# Ajuste rápido de precio y costo
│   │   └── ProductFormModal.tsx      # Alta y edición completa de producto
│   └── ProductosView.tsx             # Vista orquestadora de catálogo
└── crm/
    ├── components/
    │   ├── CustomerFilterBar.tsx     # Filtros y botones de reporte/export
    │   ├── CustomerList.tsx          # Tabla desktop y tarjetas móviles
    │   └── CustomerModal.tsx         # Alta y asignación de descuento CRM
    ├── CrmReportModal.tsx            # Informe ejecutivo de fidelización
    └── ClientesView.tsx              # Vista orquestadora CRM
```

---

## 4. Transaccionalidad ACID en Ventas (`SalesTransactionService.createSale`)

Para evitar cualquier desajuste contable o sobreventa de stock en situaciones de alta concurrencia, la venta opera dentro de una sesión transaccional de MongoDB:

```typescript
const session = await this.connection.startSession();
try {
  await session.withTransaction(async () => {
    // 1. Verificación de Idempotencia previa (evita doble cobro en reintentos móviles)
    // 2. Carga en lote de productos en 1 sola consulta (evita N+1 queries)
    // 3. Decremento atómico de stock ($inc: { stock: -qty }) y registro en Kardex
    // 4. Si hubo descuento CRM: consumo atómico de 1 solo uso (isAvailable: false)
    // 5. Creación del documento en 'sales' con numeración consecutiva única
    // 6. Ajuste atómico de saldo en la caja abierta del vendedor
  });
} finally {
  await session.endSession();
}
```

---

## 5. Matriz de Roles y Control de Acceso (RBAC)

El acceso a los endpoints se controla mediante el decorador `@Roles()` y el guard `RolesGuard`:

* **`MASTER`**:
  * Acceso sin restricciones a todos los endpoints y Kill-Switch.
  * `GET/PATCH /api/v1/master/integrations/mercadopago`: Administración exclusiva de credenciales y claves privadas de Mercado Pago.
  * `POST /api/v1/master/integrations/mercadopago/test-connection`: Prueba en vivo de autenticación contra la API oficial de Mercado Pago.
* **`ADMIN`**:
  * `POST /api/v1/users`: Creación de usuarios con sucursal asignada.
  * `PATCH /api/v1/users/:id/branch`: Reasignación de sucursal (`LOCALES` / `CARRERAS`).
  * `POST /api/v1/catalog/products`: Alta de productos.
  * `PATCH /api/v1/catalog/products/:id`: Modificación de precios de venta y datos.
  * `DELETE /api/v1/catalog/products/:id`: Desactivación lógica de artículos.
  * `GET /api/v1/sales/reports/by-user`: Auditoría de ventas por vendedor.
  * `GET /api/v1/sales/analytics/business-intelligence`: Dashboard de Inteligencia de Negocios (BI) con agregaciones de KPIs, gráficos de tendencia, mix de cobro y benchmarks.
  * `GET /api/v1/treasury/registers`: Auditoría de cajas con filtros avanzados.
  * `POST /api/v1/treasury/registers/:id/close`: Cierre directo y arqueo de cajas abiertas.
* **`CASHIER`**:
  * `POST /api/v1/sales`: Facturación en POS (sucursal forzada a `user.branch`).
  * `POST /api/v1/sales/mercadopago/create-qr-order`: Creación de orden de cobro con QR dinámico interoperable.
  * `GET /api/v1/sales/mercadopago/order-status/:externalReference`: Comprobación de acreditación del cobro en tiempo real.
  * `POST /api/v1/treasury/registers/open`: Apertura de caja (sucursal forzada).
  * `POST /api/v1/treasury/registers/:id/close`: Cierre de caja y arqueo físico del turno.
  * `GET /api/v1/treasury/registers/:id/summary`: Obtención del arqueo preliminar.
  * `POST /api/v1/treasury/operations`: Registro de gastos de mostrador.
* **`CRM`**:
  * `POST /api/v1/crm/customers`: Alta de clientes (sucursal forzada).
  * `PATCH /api/v1/crm/customers/:id/discount`: Asignación de descuento de 1 solo uso.
  * Bloqueado por guard en `/sales` y `/treasury` (HTTP 403 Forbidden).
* **`PÚBLICO / IPN`**:
  * `POST /api/v1/sales/mercadopago/webhook`: Webhook de notificación instantánea para la pasarela de pagos.

---

## 6. Blindaje de Seguridad y Anti-Fuerza Bruta (OWASP Top 10)

El sistema implementa una arquitectura defensiva en capas contra ataques de fuerza bruta, password spraying y denegación de servicio (DoS) en la capa de autenticación:

1. **Guardián de Tasa Deslizante (`RateLimiterGuard`)**:
   * Ubicación: `backend/src/common/guards/rate-limiter.guard.ts`.
   * Se aplica a rutas críticas mediante el decorador `@Throttle({ limit: 12, ttlSeconds: 60 })`.
   * Registra el consumo por IP en una ventana de tiempo deslizante en memoria.
   * Si la tasa es superada, rechaza la petición de inmediato con `429 Too Many Requests` e inyecta la cabecera estándar `Retry-After: <segundos>`. Esto previene el agotamiento de CPU ocasionado por hashing repetitivo de `bcrypt`.

2. **Detección Dual de Ataques por Credencial e IP (`AuthService`)**:
   * Ubicación: `backend/src/modules/auth/auth.service.ts`.
   * Registra los fallos bajo claves independientes: `email:<correo>` e `ip:<direccion_ip>`.
   * Umbral estricto: **8 intentos fallidos consecutivos** dentro de un margen de **60 segundos**.
   * Bloquea tanto la cuenta afectada como la IP atacante (mitigando ataques de Password Spraying horizontal).
   * Al autenticarse satisfactoriamente con la contraseña correcta, el contador en memoria se resetea inmediatamente.

3. **Interfaz Móvil con Temporizador en Vivo (`LoginView.tsx`)**:
   * Ubicación: `mobile/src/modules/auth/LoginView.tsx`.
   * Captura el código HTTP 429 y los metadatos `retryAfterSeconds`.
   * Activa un temporizador visual descendente con alerta ámbar y deshabilita automáticamente los campos de texto y el botón de ingreso hasta que concluya el período de enfriamiento.

---

## 7. Arquitectura del Modo Offline Parcial y Cola Outbox

Para garantizar resiliencia en puntos de venta con conectividad intermitente, el frontend implementa el patrón **Local-First Outbox Pattern**:

1. **Servicio de Sincronización Offline (`OfflineSyncService`)**:
   * Ubicación: `mobile/src/services/offline/offline-sync.service.ts`.
   * **Cola Local Persistente**: Almacena las ventas completadas sin conexión en `localStorage` (`justi_offline_sales_queue`).
   * **Generación de Folio Provisional**: Genera comprobantes con formato `OFF-YYYYMMDD-[HEX6]` (ej. `OFF-20261110-3D9A1B`).
   * **Caché Local de Catálogo y CRM**: Mantiene copias locales de productos, categorías y clientes frecuentes en `justi_pos_catalog_cache_v1` y `justi_offline_customers_cache`.
   * **Reintento Idempotente**: Cada venta se encola con una `idempotencyKey` única. Al enviar a `POST /sales`, el backend garantiza que duplicados por timeout de red retornen `{ idempotentReplay: true }` sin descontar doble stock ni duplicar arqueos.

2. **Hook de Estado de Red (`useNetworkStatus`)**:
   * Ubicación: `mobile/src/hooks/useNetworkStatus.ts`.
   * Escucha eventos `window.addEventListener('online')` y `window.addEventListener('offline')` junto con los eventos de cola `justi:offline-queue-changed` y `justi:offline-sync-completed`.
   * Expone `isOnline`, `pendingCount`, `isSyncing` y el despachador manual `syncNow(token)`.

3. **Auto-Sincronización en `App.tsx`**:
   * Al detectar la transición `offline` ➔ `online` con token de sesión activo, `App.tsx` dispara automáticamente `syncNow()` en segundo plano sin interrumpir al cajero.
   * La barra superior `JustiTopbar` y la vista `NuevaVentaView` reflejan en tiempo real el contador de pendientes y el progreso del envío.

---

## 8. Arquitectura de Integración con Mercado Pago (Dynamic QR & Webhooks)

La pasarela de Mercado Pago está desacoplada y administrada bajo control de acceso de privilegio mínimo:

1. **Gestión Exclusiva por Rol MASTER**:
   * **Servicio**: `backend/src/modules/master/services/mercadopago-master.service.ts`.
   * **Controlador**: `backend/src/modules/master/master.controller.ts` (`@Roles(UserRole.MASTER)`).
   * **Esquema de Base de Datos**: Propiedad `mercadoPago` en `system_settings` (`key: 'GLOBAL_CONFIG'`), validada por `master.json-schema.ts`.
   * **Zero-Knowledge Masking**: El token de acceso y el secreto de webhook nunca se exponen al frontend en texto plano (`APP_USR-****-****-****-a1b2`). Al guardar cambios generales, si el frontend envía el token enmascarado con asteriscos, el backend conserva el secreto original sin sobrescribirlo.
   * **Test de Conectividad en Vivo**: `POST /master/integrations/mercadopago/test-connection` realiza un ping HTTP directo a `https://api.mercadopago.com/users/me` para verificar credenciales, obteniendo el `nickname` y el estado de la cuenta del vendedor sin intermediarios.

2. **Generación de QR Dinámico en Mostrador (POS)**:
   * **Servicio**: `backend/src/modules/sales/services/mercadopago-pos.service.ts`.
   * **Controlador**: `backend/src/modules/sales/sales.controller.ts` (`@Roles(UserRole.CASHIER)`).
   * **Flujo**:
     1. Cajero presiona cobro con *QR Mercado Pago* en `NuevaVentaView.tsx`.
     2. El frontend invoca `POST /sales/mercadopago/create-qr-order` enviando total, referencia externa (`MP-YYYYMMDD-HEX6`) y datos de sucursal.
     3. El backend llama a `https://api.mercadopago.com/checkout/preferences` usando las credenciales activas en `system_settings` y genera el código QR dinámico compatible con cualquier billetera interoperable.
     4. `MercadoPagoQrModal.tsx` proyecta el código en pantalla y sondea el estado (`GET /sales/mercadopago/order-status/:externalReference`) cada 3.5 segundos contra `https://api.mercadopago.com/v1/payments/search`.
     5. Al acreditarse (`status: 'approved'`), la venta se confirma automáticamente y se adjunta el `paymentId` al comprobante final.

3. **Recepción Desacoplada de Webhooks (IPN)**:
   * **Controlador**: `backend/src/modules/sales/mercadopago-webhook.controller.ts`.
   * **Ruta Pública**: `POST /sales/mercadopago/webhook`.
   * Al estar separado de `SalesController` (que requiere token JWT de cajero), este endpoint público recibe notificaciones asíncronas de Mercado Pago respondiendo inmediatamente con HTTP 200 OK para evitar reintentos innecesarios.

---

## 9. Comandos de Desarrollo y Testing

```bash
# Ejecutar las 51 pruebas unitarias del backend (Jest)
npm --prefix backend test

# Compilar backend para producción (NestJS CLI)
npm --prefix backend run build

# Iniciar backend en desarrollo
npm --prefix backend run start:dev

# Compilar frontend móvil PWA (TypeScript + Vite)
npm --prefix mobile run build

# Iniciar frontend móvil en desarrollo
npm --prefix mobile run dev

# Regenerar manuales oficiales en PDF
python scripts/generate_pdfs.py
```
