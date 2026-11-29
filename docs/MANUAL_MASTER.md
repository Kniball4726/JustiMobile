# Manual Operativo — Rol MASTER (Superadministrador)
**Sistema JustiMobile POS & CRM**  
*Plataforma SaaS Multi-Tenant — Administración Central y Control Global*

---

## 1. Identificación y Acceso al Sistema
* **Rol en el Sistema**: `MASTER`
* **Nivel de Privilegios**: Nivel 0 (Acceso irrestricto a todos los módulos y configuraciones críticas).
* **Credencial por Defecto**:
  * **Email**: `glrd4726ml@gmail.com`
  * **Contraseña**: la entrega el administrador del sistema (no se documenta aquí)
* **Acceso Web / Móvil**: Menú superior permanente y acceso directo a **Control Master**.

---

## 2. Responsabilidades Principales
El usuario con rol **MASTER** es el propietario técnico y operativo de la plataforma JustiMobile. Es el único perfil habilitado para intervenir la seguridad central, activar contingencias, auditar API Keys y operar cualquier sucursal sin restricciones.

---

## 3. Menú por Funciones y Pestañas de Control Master

Para facilitar la administración sin saturar la pantalla con desplazamientos infinitos, la vista de **Control Master** está organizada en 4 pestañas temáticas de acceso inmediato:

### 3.1. Pestaña 🏢 Empresas & Marca (Multi-Tenant)
* **Gestión de Empresas**: Alta de empresas con Razón Social, CUIT, Email, Dirección y enlace de logotipo. Permite suspender o reactivar empresas en caliente.
* **Personalización de Marca**: Modificación en tiempo real del nombre de fantasía, logotipo institucional y eslogan corporativo con propagación inmediata a toda la aplicación.

### 3.2. Pestaña 🔌 Integraciones (Mercado Pago & AFIP / ARCA)
* **Selector Multi-Tenant de Empresa Jurídica**: En la cabecera de la pestaña, el Master selecciona para cuál de las empresas registradas desea configurar las pasarelas o certificados. Cada razón social mantiene sus credenciales 100% aisladas.
* **Mercado Pago (QR Dinámico por Empresa)**:
  * Interruptor de activación general independiente para la empresa seleccionada.
  * Alternador de entornos **Sandbox (Pruebas)** y **Producción**.
  * Carga y actualización de `Access Token`, `Public Key`, `Webhook Secret` y `POS ID` específicos de la cuenta bancaria de esa empresa.
  * **Almacenamiento Zero-Knowledge**: Los tokens sensibles se almacenan enmascarados (`APP_USR-****-****-****-a1b2`).
  * **Prueba de Conexión en Vivo**: Botón de validación directa contra los servidores oficiales de Mercado Pago.
* **Facturación AFIP / ARCA (por Empresa)**:
  * Configuración de CUIT emisor, Punto de Venta, Certificado digital X.509 y Clave Privada propios de cada empresa.
  * Botón de prueba de conexión en tiempo real contra los web services de AFIP.

### 3.3. Pestaña 🛡️ Seguridad & APIs
* **Interruptor de Emergencia (Kill-Switch)**:
  * **Pausar Módulo POS**: Bloquea inmediatamente la facturación en todas las cajas ante inventarios o auditorías.
  * **Pausar Módulo CRM**: Impide la asignación o consumo de descuentos.
  * Notificación con motivo visible a los operadores.
* **Generador de API Keys Externas**:
  * Emisión de llaves con prefijo criptográfico y permisos segmentados (`pos:read`, `pos:write`, `crm:read`, etc.).
  * Revocación inmediata en caso de desvinculación o fuga de credenciales.

### 3.4. Pestaña 📜 Bitácora de Auditoría Global
* Historial cronológico inmutable de operaciones almacenado en `audit_logs`.
* Registro detallado de usuario, IP de conexión, User-Agent, colección afectada y acción ejecutada.

---

## 4. Operación en Cualquier Sucursal
* A diferencia de los cajeros que tienen sucursal bloqueada, el rol **MASTER** puede cambiar libremente entre `LOCALES` y `CARRERAS` en cualquier formulario o informe.
* Puede abrir y cerrar cajas en cualquiera de las sucursales y procesar ventas de prueba o corrección.

---

## 5. Matriz de Permisos del Rol MASTER

| Módulo | Visualización | Creación | Modificación | Eliminación / Cierre |
| :--- | :---: | :---: | :---: | :---: |
| **Kill-Switch / Ajustes Globales** | SÍ | SÍ | SÍ | SÍ |
| **API Keys Externas** | SÍ | SÍ | SÍ | SÍ |
| **Mercado Pago (APIs & Claves)** | SÍ | SÍ | SÍ | SÍ |
| **AFIP / ARCA (Facturación)** | SÍ | SÍ | SÍ | SÍ |
| **Empresas & Branding** | SÍ | SÍ | SÍ | SÍ |
| **Operadores y Sucursales** | SÍ | SÍ | SÍ | SÍ |
| **Catálogo y Precios** | SÍ | SÍ | SÍ | SÍ |
| **Punto de Venta (POS)** | SÍ | SÍ | SÍ | SÍ |
| **Tesorería y Cajas** | SÍ | SÍ | SÍ | SÍ |
| **Clientes CRM** | SÍ | SÍ | SÍ | SÍ |
| **Auditoría de Ventas** | SÍ | SÍ | SÍ | SÍ |

---

## 6. Asistente JustiBot (Ayuda Guiada en Pantalla)

El botón flotante del **Asistente JustiBot** (`🤖 Ayuda`) incluye guías operativas especializadas para el rol Master con accesos directos a cada pestaña:
* **Empresas y Marca**: Alta y edición de inquilinos y logotipos.
* **Kill-Switch de Mantenimiento**: Activación preventiva para congelar accesos no autorizados.
* **Administración Zero-Knowledge de Mercado Pago**: Verificación de tokens y prueba en vivo.
* **Gestión de API Keys Externas**: Emisión con permisos mínimos (Scoping) y revocación inmediata.
* **Auditoría Global**: Inspección de registros inmutables en `audit_logs`.
