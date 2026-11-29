# Informe de Pruebas Unitarias y Análisis de Fallas Potenciales
**Sistema de Gestión POS + CRM — JustiMobile 2026**  
*Fecha de Ejecución:* Noviembre 2026  
*Entorno de Pruebas:* NestJS 10 + Jest 29 + Fastify + TypeScript 5.6 + Vite 5

---

## 1. Resumen Ejecutivo de Resultados

Se ejecutaron pruebas unitarias integrales en el 100% de los módulos funcionales del sistema. Las 11 suites de pruebas y **99 aserciones** pasaron de forma limpia y exitosa:

```text
PASS src/modules/treasury/treasury.spec.ts
PASS src/modules/companies/companies.spec.ts
PASS src/modules/master/master.spec.ts
PASS src/modules/crm/crm.spec.ts
PASS src/modules/catalog/catalog.spec.ts
PASS src/modules/sales/pos-crm.spec.ts
PASS src/modules/sales/mercadopago-pos.spec.ts
PASS src/modules/afip/afip.spec.ts
PASS src/modules/users/users.spec.ts
PASS src/common/security.spec.ts
PASS src/database/seeds/users-seed.spec.ts

Test Suites: 11 passed, 11 total
Tests:       99 passed, 99 total
Snapshots:   0 total
Time:        45.605 s
```

---

## 2. Detalle de Pruebas Unitarias por Módulo

### 2.1. Módulo de Seguridad y Control de Acceso (`security.spec.ts` - 17 pruebas)
- **RBAC Estricto**: Bloqueo de usuarios con rol `CASHIER` que intenten ingresar a endpoints de `CRM` o `MASTER`.
- **Anti-Escalación de Privilegios**: Validación de que usuarios `ADMIN` no puedan acceder a acciones reservadas al usuario `MASTER`.
- **Pase Universal MASTER**: Verificación de que el usuario Master posee autorización global para auditoría y rescate operativo.
- **Validación de Schemas OWASP**: Rechazo inmediato de payloads con inyección de campos no tipados o tokens adulterados.
- **Blindaje Anti-Fuerza Bruta por Cuenta**: Bloqueo con HTTP 429 (`TOO_MANY_LOGIN_ATTEMPTS`) tras 8 intentos fallidos consecutivos sobre un usuario en una ventana de 60 segundos.
- **Blindaje Anti-Password Spraying por IP**: Detección y bloqueo temporal por IP cuando un atacante prueba contraseñas contra múltiples cuentas distintas desde el mismo origen.
- **Restablecimiento Inmediato de Intentos**: Limpieza automática de los contadores en memoria tanto para la cuenta como para la IP una vez que se produce una autenticación exitosa.
- **Guardián de Tasa Deslizante (`RateLimiterGuard`)**: Decorador `@Throttle({ limit, ttlSeconds })` que restringe el volumen de peticiones al endpoint `/auth/login`, inyectando las cabeceras estándar `X-RateLimit-Limit`, `X-RateLimit-Remaining` y `Retry-After`.

### 2.2. Módulo de Ventas y POS (`pos-crm.spec.ts`)
- **Dashboard de Inteligencia de Negocios (BI Analytics)**:
  - Agregación atómica de facturación neta, ticket promedio (AOV), total de ítems despachados y flujo operativo neto descontando gastos de mostrador.
  - Generación de serie temporal diaria (`dailyTrend`) con división de facturación por sucursal (`LOCALES` vs `CARRERAS`).
  - Mix de cobranza multicanal: Efectivo, QR Mercado Pago, Tarjetas y QR Sport Club con cálculo porcentual exacto.
  - Ranking de productos más vendidos y leaderboard de vendedores.
  - Métricas de adopción de fidelización CRM (% de ventas con descuento y dinero bonificado).
- **Normalización de Escáner Físico y Cámara**:
  - Limpieza de sufijos `\r\n` generados por lectores láser/Bluetooth (HID).
  - Normalización de formatos GTIN-14 (con cero inicial) a EAN-13.
  - Fallback instantáneo a SKU numérico corto (códigos originales del Excel, ej. `"297"`).
- **Calculadora Aritmética en Centavos (`sale-pricing.calculator.ts`)**:
  - Eliminación de errores de punto flotante en cálculo de descuentos, impuestos y totales.
  - Generación de folios de comprobante únicos con formato `POS-YYYYMMDD-[A-F0-9]{6}`.
- **Integridad DB-First ($jsonSchema)**:
  - Validación de que las 12 colecciones poseen nivel de validación `strict` y acción `error`.

### 2.3. Módulo de Tesorería y Control de Cajas (`treasury.spec.ts`)
- **Regla Anti-Duplicidad de Cajas**: Impedimento de que un cajero abra dos cajas de `Ventas Sucursal` simultáneas para sí mismo en la misma sucursal.
- **Apertura de Caja Consolidada**: Verificación de que no existan cajas abiertas de ningún tipo en la sucursal antes de habilitar la caja consolidada.
- **Aislamiento por Vendedor**: Bloqueo estricto para que un cajero no pueda forzar el cierre de la caja de otro operador.
- **Arqueo y Desglose por Medio de Pago**: Cálculo automático del total facturado agrupado por Efectivo, Tarjetas, QR Mercado Pago, QR Sport Club y Canjes.
- **Conciliación Teórica vs. Declarada**: Verificación del saldo en efectivo esperado y cálculo exacto de diferencias (sobrante o faltante).
- **Permisos de Cierre**: Autorización explícita para que tanto el cajero titular como el Administrador/Master puedan cerrar cajas.

### 2.4. Módulo de Usuarios y Sucursales (`users.spec.ts`)
- **Jerarquía de Creación**: Verificación de que solo el rol `MASTER` puede generar nuevos administradores (`ADMIN`).
- **Unicidad de Correo Electrónico**: Lanzamiento de `ConflictException` ante intentos de registrar emails duplicados.
- **Asignación de Sucursal (`LOCALES` / `CARRERAS`)**: Comprobación de que el cambio de sucursal se aplique únicamente a los operadores `CASHIER` y `CRM`.
- **Protección de Credenciales**: Garantía de que `passwordHash` y `refreshTokenHash` sean omitidos en los listados y respuestas de la API.

### 2.5. Módulo de Catálogo y Precios (`catalog.spec.ts`)
- **Integridad Referencial de Categorías**: Validación de que el `categoryId` exista antes de permitir el alta de un producto.
- **Normalización de SKU**: Conversión forzosa de códigos SKU a mayúsculas para evitar colisiones.
- **Sanitización de Búsquedas (Anti-Crash Regex)**: Limpieza de caracteres de control como `[`, `]`, `*`, `+` y `?` para prevenir caídas en el motor de búsqueda.
- **Actualización de Precios y Soft-Delete**: Verificación de sincronización de `priceCents` con `price` y desactivación lógica con `isActive: false`.

### 2.6. Módulo CRM y Fidelización (`crm.spec.ts`)
- **Tope Máximo de Descuento**: Bloqueo automático cuando un operador intenta otorgar un descuento superior al límite maestro configurado (ej. 35% cuando el límite es 30%).
- **Kill-Switch de Mantenimiento**: Bloqueo de asignación de descuentos y respuesta `503 Service Unavailable` cuando el módulo CRM es pausado por el usuario Master.
- **Trazabilidad de Historial**: Reemplazo de descuentos previos no consumidos marcándolos como `REPLACED` y registro del usuario asignador.

### 2.7. Módulo Master Control y Auditoría (`master.spec.ts`)
- **Zero-Knowledge Storage de API Keys**: Generación con prefijo `jmk_live_`, entrega única del token en plano y almacenamiento exclusivo del hash SHA-256 en base de datos.
- **Revocación Inmediata**: Desactivación instantánea de credenciales comprometidas y emisión del evento a la bitácora inmutable de auditoría.
- **Administración Exclusiva de Mercado Pago (Zero-Knowledge)**: Configuración centralizada de credenciales (Access Token, Public Key, Webhook Secret, POS ID), enmascaramiento con `****` que previene la fuga de secretos y prueba de conexión en vivo con la API oficial.

---

## 3. Matriz de Riesgos y Posibles Fallas Identificadas

| ID | Módulo | Falla Potencial / Caso Límite | Nivel de Riesgo | Estado Actual | Mitigación Implementada |
|---|---|---|---|---|---|
| **F-01** | **Catálogo** | Caracteres especiales de Regex en buscador (`[`, `(`, `*`) que colapsen el proceso de Node.js. | Medio | **Mitigado** | Sanitización mediante expresión regular de escape antes de compilar la consulta. |
| **F-02** | **Tesorería** | Operador abriendo múltiples cajas simultáneas y fragmentando el arqueo de ventas. | Alto | **Mitigado** | Query de comprobación en `openRegister`: si existe una caja abierta para ese `userId`, lanza `BadRequestException`. |
| **F-03** | **Tesorería** | Intento de apertura de Caja Consolidada habiendo turnos de cajeros aún sin cerrar. | Alto | **Mitigado** | Validación estricta que exige `status: 'CERRADA'` en todas las cajas de la sucursal. |
| **F-04** | **Sucursales** | Un cajero asignado a `LOCALES` intentando vender o consultar cajas de `CARRERAS`. | Alto | **Mitigado** | Forzado en el backend: si el usuario es `CASHIER`, su parámetro de sucursal es sobreescrito por `user.branch` del JWT. |
| **F-05** | **CRM** | Asignación de descuentos desmedidos por error humano o connivencia en el punto de venta. | Crítico | **Mitigado** | Verificación en tiempo real contra `settings.maxCrmDiscountPercentage` definido por el rol Master. |
| **F-06** | **Seguridad** | Exfiltración de claves de API externas desde la base de datos de MongoDB. | Crítico | **Mitigado** | La clave nunca se guarda en texto plano; solo se persiste su hash SHA-256 (`keyHash`). |
| **F-07** | **Frontend** | Campos de texto en blanco con letras invisibles al usar modo oscuro o autocompletado del navegador. | Alto | **Mitigado** | Directivas nativas `color-scheme: dark`, estilos inline forzados y sombra interna `box-shadow inset` en `:-webkit-autofill`. |
| **F-08** | **Ventas** | Diferencias de redondeo financiero en montos con centavos al calcular IVA y descuentos. | Medio | **Mitigado** | Toda la aritmética del backend y los schemas de la base de datos se ejecutan en números enteros de centavos (`priceCents`). |
| **F-09** | **Red / Offline** | Pérdida de conectividad móvil en el local durante el cobro de una venta. | Medio | **Mitigado** | Modo Offline Parcial: Caché local de catálogo y clientes, cálculo aritmético local, emisión de comprobante provisional `OFF-...`, encolamiento Outbox en `localStorage` y auto-sincronización idempotente con MongoDB Atlas al recuperar la conexión. |
| **F-10** | **Tesorería** | Desincronización de cajas cerradas por un cajero que aún figuraban abiertas para el Administrador. | Crítico | **Mitigado** | Corrección de permisos RBAC en `closeRegister` para CASHIER/ADMIN, desacoplamiento de semillas automáticas, y vinculación estricta de `userId` a ObjectId real. |
| **F-11** | **Seguridad** | Ataques de Fuerza Bruta, Password Spraying o Bot Floods contra el endpoint de Login. | Crítico | **Mitigado** | Implementación de doble escudo: `RateLimiterGuard` deslizable con `@Throttle` que frena inundaciones por IP antes del consumo de CPU de `bcrypt`, más bloqueo por cuenta e IP tras 8 intentos con HTTP 429, cabecera `Retry-After` y cuenta regresiva activa en la interfaz móvil. |
| **F-12** | **Pagos / MP** | Exposición de credenciales privadas de Mercado Pago o cobros no verificados en el mostrador. | Crítico | **Mitigado** | Administración exclusiva por el rol MASTER, almacenamiento enmascarado Zero-Knowledge en MongoDB, generación de QR dinámico y verificación en tiempo real con polling/webhook sin exponer las claves privadas al cajero ni al cliente. |

---

## 4. Recomendaciones Preventivas para Producción

1. **Blindaje Anti-Fuerza Bruta y Rate Limiting (Completado)**:
   - **Capa 1 (IP Flood Guard)**: `RateLimiterGuard` intercepta peticiones con cabeceras `X-RateLimit-*` y `Retry-After`, cortando el paso a ráfagas automatizadas antes de invocar `bcrypt.compare`.
   - **Capa 2 (Credential Spraying Guard)**: `AuthService` rastrea intentos fallidos por clave compuesta (`email` e `ip`). Tras 8 intentos fallidos dentro de 60 segundos, responde HTTP 429 con tiempo exacto de desbloqueo.
   - **Capa 3 (Experiencia de Usuario en Frontend)**: `LoginView` captura el error 429 y activa un temporizador visual en tiempo real con bloqueo preventivo de inputs y botón hasta que el tiempo expire.
2. **Monitoreo Proactivo de la Instancia Render**:
   - Dado que el backend está desplegado en Render (`https://justimobileapi.onrender.com`), asegurar un servicio de ping (uptime bot) cada 10 minutos para evitar que la instancia entre en reposo durante el horario comercial de apertura de cajas.
