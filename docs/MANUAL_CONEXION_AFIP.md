# JustiMobile — Manual de Conexión a la API de AFIP / ARCA (WSFEv1)

## Facturación Electrónica Oficial con CAE y Código QR Normativo (RG 4291/2018)

---

### Resumen Ejecutivo y Alcance

Este manual técnico y operativo describe el procedimiento paso a paso para conectar el sistema **JustiMobile POS & CRM** con los Servicios Web de la **AFIP / ARCA** (Agencia de Recaudación y Control Aduanero, ex AFIP) de la República Argentina.

La responsabilidad de conexión, certificados digitales y claves privadas recae exclusivamente en el usuario con rol **`MASTER`** a través del módulo **Control Master**, garantizando seguridad con política **Zero-Knowledge** (las claves privadas nunca se exponen al navegador).

---

### 1. Requisitos Previos

Antes de comenzar el proceso, la empresa o contribuyente debe disponer de:
1. **CUIT activo** registrado ante AFIP / ARCA.
2. **Clave Fiscal con Nivel de Seguridad 3 o superior**.
3. Computadora con herramienta de generación criptográfica (**OpenSSL** instalado en Windows, Linux o macOS).
4. Cuenta activa con rol **`MASTER`** en JustiMobile.

---

### 2. Flujo Integral de Homologación y Producción

La integración con AFIP comprende dos servicios web fundamentales:
- **WSAA (Web Service de Autenticación y Autorización):** Valida el certificado digital X.509 de JustiMobile y emite un Ticket de Acceso (TA) compuesto por un `token` y una `sign` con vigencia temporal.
- **WSFEv1 (Web Service de Factura Electrónica versión 1):** Servicio transaccional que recibe las solicitudes de facturación (`FECAESolicitar`) y devuelve el **CAE** (Código de Autorización Electrónico) y su fecha de vencimiento.

---

### 3. Paso a Paso: Obtención de Certificados Digitales (X.509)

#### Paso 3.1. Generación de la Clave Privada (.key)
Abra una terminal o consola de comandos y ejecute:

```bash
openssl genrsa -out privada_justimobile.key 2048
```
*Este comando genera una clave privada RSA de 2048 bits (`privada_justimobile.key`). Guárdela en un lugar seguro.*

#### Paso 3.2. Generación del Certificate Signing Request (.csr)
Genere la solicitud de firma de certificado completando los datos de la empresa:

```bash
openssl req -new -key privada_justimobile.key -subj "/C=AR/O=JustiMobile/CN=justimobile_pos/serialNumber=CUIT 30712345678" -out pedido_afip.csr
```
> **Nota:** Reemplace `30712345678` por el CUIT real de la empresa o contribuyente titular.

#### Paso 3.3. Subir el CSR al Portal de AFIP / ARCA
1. Ingrese con CUIT y Clave Fiscal a [https://www.afip.gob.ar](https://www.afip.gob.ar).
2. Diríjase al servicio **«Administración de Certificados Digitales»** (si no lo tiene visible, actívelo desde el «Administrador de Relaciones de Clave Fiscal»).
3. Seleccione la empresa o contribuyente.
4. Haga clic en **«Agregar Alias»**:
   - **Nombre de Alias:** `justimobile-pos`
   - **Archivo CSR:** Seleccione el archivo `pedido_afip.csr` generado en el paso 3.2.
5. Confirme la operación. La AFIP generará y pondrá a disposición la descarga del certificado digital firmado (`justimobile.crt`).

---

### 4. Delegación del Servicio de Facturación Electrónica

Una vez generado el alias y su certificado digital, es indispensable vincularlo a los Web Services:

1. En el portal de AFIP, ingrese a **«Administrador de Relaciones de Clave Fiscal»**.
2. Haga clic en **«Nueva Relación»** y luego en **«Buscar Servicio»**.
3. Seleccione el logotipo de **AFIP** -> **WebServices**:
   - Para Pruebas: Seleccione **«Facturación Electrónica (Web Service de Factura Electrónica - Testing / Homologación)»**.
   - Para Producción: Seleccione **«Facturación Electrónica (Web Service de Factura Electrónica - Producción)»**.
4. En el campo **«Representante / Alias»**, busque y seleccione el alias creado previamente (`justimobile-pos`).
5. Confirme la delegación.

---

### 5. Alta del Punto de Venta en AFIP

El Punto de Venta para Web Services **no puede ser el mismo** que el de comprobantes manuales en papel ni el de controladores fiscales físicos. Debe crearse uno exclusivo para Facturación Electrónica:

1. En el portal de AFIP, ingrese a **«Administración de Puntos de Venta y Domicilios»**.
2. Seleccione la empresa o titular.
3. Haga clic en **«A/B/M Puntos de Venta»** -> **«Agregar»**.
4. Complete los datos obligatorios:
   - **Número de Punto de Venta:** Ej. `0001` o `0002` (el número asignado).
   - **Nombre de Fantasía:** `JustiMobile POS`
   - **Sistema / Vinculación:** Seleccione **«Factura Electrónica - Web Services»**.
   - **Domicilio:** Seleccione la sucursal correspondiente.
5. Guarde el registro y tome nota del número de punto de venta.

---

### 6. Carga de Credenciales en el Panel Master de JustiMobile

1. Inicie sesión en JustiMobile con el usuario **`MASTER`**.
2. En la barra superior o menú lateral, ingrese a **«Control Master»**.
3. Ubique la tarjeta **«Facturación Electrónica AFIP / ARCA (WSFEv1 & CAE Fiscal)»**.
4. Complete los parámetros de conexión:
   - **Habilitar Facturación Electrónica en POS:** Active la casilla de verificación.
   - **Entorno Producción Real:** Déjela desmarcada mientras se realicen pruebas en Homologación; márquela únicamente al pasar a facturación fiscal real.
   - **CUIT de la Empresa / Titular:** Ingrese los 11 dígitos numéricos sin guiones (el sistema valida automáticamente el algoritmo Módulo 11).
   - **Punto de Venta AFIP (Pto Vta):** Ingrese el número registrado en el Paso 5 (ej. `1`).
   - **Comprobante por Defecto:** Seleccione `Factura B` (Consumidor Final) o `Factura C` (Monotributo).
   - **Certificado Digital X.509:** Abra el archivo `.crt` descargado de AFIP con un editor de texto (Notepad) y pegue el bloque completo:
     ```text
     -----BEGIN CERTIFICATE-----
     MIIDvDCCAqSgAwIBAgII...
     -----END CERTIFICATE-----
     ```
   - **Clave Privada (.key):** Abra el archivo `privada_justimobile.key` generado en el Paso 3.1 y pegue el contenido:
     ```text
     -----BEGIN PRIVATE KEY-----
     MIIEvgIBADANBgkqhki...
     -----END PRIVATE KEY-----
     ```
5. Haga clic en **«Guardar Configuración AFIP»**. El sistema almacenará los datos en MongoDB con resguardo **Zero-Knowledge**.

---

### 7. Prueba de Conexión en Vivo (FEDummy)

Para verificar que la infraestructura de red, DNS y servidores de AFIP estén operativos:

1. En la tarjeta de AFIP del Control Master, haga clic en el botón **«Probar Conexión con AFIP (FEDummy)»**.
2. El sistema enviará una consulta SOAP nativa al endpoint oficial de AFIP (`service.asmx`).
3. El panel mostrará de inmediato el diagnóstico:
   - **AppServer:** `OK` (Servidor de aplicaciones de AFIP disponible).
   - **DbServer:** `OK` (Base de datos tributaria accesible).
   - **AuthServer:** `OK` (Servidor de autenticación operativo).
   - **Latencia:** Tiempo de respuesta en milisegundos.

---

### 8. Emisión de Comprobantes Fiscales y Código QR en Mostrador

Una vez activada la facturación:
- Al registrar una venta en el **Punto de Venta (POS)**, JustiMobile procesará el cobro atómico e invocará automáticamente a `AfipInvoiceService`.
- Se solicitará a AFIP el **CAE** y su fecha de vencimiento.
- El comprobante digital y la impresión térmica incorporarán el **Código QR oficial** codificado en Base64 según la **RG AFIP 4291/2018**, permitiendo al comprador escanearlo con la app de AFIP o cualquier lector de cámara para verificar la autenticidad del comprobante en `https://www.afip.gob.ar/fe/qr/?p=...`.

---

### 9. Tabla de Códigos de Comprobantes Oficiales

| Tipo de Comprobante | Código AFIP | Destinatario Habitual |
| :--- | :--- | :--- |
| **Factura A** | `1` | Responsable Inscripto a Responsable Inscripto (discrimina IVA). |
| **Nota de Débito A** | `2` | Ajuste en cuenta de Responsable Inscripto. |
| **Nota de Crédito A**| `3` | Devolución o anulación de Factura A. |
| **Factura B** | `6` | Responsable Inscripto a Consumidor Final, Exento o Monotributista. |
| **Nota de Débito B** | `7` | Ajuste a Consumidor Final. |
| **Nota de Crédito B**| `8` | Devolución o anulación de Factura B. |
| **Factura C** | `11` | Emisor Monotributista a cualquier destinatario. |
| **Nota de Débito C** | `12` | Ajuste de Monotributista. |
| **Nota de Crédito C**| `13` | Devolución o anulación de Factura C. |

---

### 10. Matriz de Resolución de Incidentes y Errores Habituales

| Código de Error / Síntoma | Causa Frecuente | Solución Inmediata |
| :--- | :--- | :--- |
| **CUIT inválido: formato o dígito incorrecto** | Error de tipeo en el CUIT cargado en el panel Master. | Verifique que el CUIT tenga 11 dígitos y que respete el algoritmo Módulo 11. |
| **Error 10001: No autorizado a emitir en PtoVta** | El Punto de Venta cargado en JustiMobile no coincide con el dado de alta en AFIP. | Verifique en «Administración de Puntos de Venta» que el número sea de tipo «Factura Electrónica - Web Services». |
| **Certificado revocado o vencido** | El certificado X.509 superó su período de vigencia (habitualmente 1 o 2 años). | Genere un nuevo CSR (Paso 3.2), firme el nuevo `.crt` en AFIP y actualícelo en Control Master. |
| **Firma inválida / CMS rechazado por WSAA** | La clave privada no coincide con la clave pública del certificado digital. | Asegúrese de no regenerar la clave privada después de haber enviado el CSR a firmar. |
| **Timeout en FEDummy** | Inestabilidad momentánea en los servidores centrales de AFIP / ARCA. | El sistema almacena la venta localmente y permite reintentar la obtención de CAE sin duplicar cobros. |

---

*Manual elaborado y certificado por el Equipo de Arquitectura de Software de JustiMobile.*
