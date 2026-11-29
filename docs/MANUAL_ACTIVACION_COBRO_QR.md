# Manual de Activación y Operación — Cobros con QR Mercado Pago
**Sistema JustiMobile POS & CRM**  
*Plataforma SaaS Multi-Tenant — Guía Oficial de Puesta en Marcha y Cobro Digital*

---

## 1. Resumen Ejecutivo y Alcance
Este manual describe el procedimiento paso a paso para activar, configurar y operar el módulo de **Cobro con Código QR Dinámico e Interoperable de Mercado Pago** en la plataforma JustiMobile.

La solución permite:
* **Generación dinámica de QR**: El importe exacto de la venta se codifica en el QR; el cliente no necesita tipear montos en su celular.
* **Interoperabilidad Total**: El cliente puede escanear y pagar desde la app de **Mercado Pago** o desde cualquier billetera bancaria adherida a Transferencias 3.0 (**MODO, Cuenta DNI, BNA+, Galicia, BBVA, Santander, Ualá**, etc.).
* **Acreditación Automática**: El sistema sondea el estado de la transacción cada 3.5 segundos y aprueba la venta en pantalla sin que el cajero deba refrescar el navegador.
* **Seguridad Zero-Knowledge**: La administración de credenciales es 100% exclusiva del rol **MASTER**. Los tokens y secretos nunca se exponen en texto plano ante operadores ni en reportes visuales.

---

## 2. Requisitos Previos y Obtención de Credenciales
Antes de activar la pasarela en JustiMobile, el titular o responsable técnico del negocio debe obtener las credenciales oficiales emitidas por Mercado Pago:

### 2.1. Ingreso al Portal de Desarrolladores
1. Inicie sesión en [Mercado Pago Developers](https://www.mercadopago.com.ar/developers) con la cuenta comercial titular del negocio.
2. Diríjase a la sección superior **"Tus integraciones"**.
3. Si aún no creó la aplicación, presione **"Crear aplicación"**:
   * **Nombre de la aplicación**: `JustiMobile POS`.
   * **Tipo de solución**: Seleccione *Pagos en línea / Punto de venta*.
   * **Modelo de integración**: *Checkout Pro / Código QR*.

### 2.2. Obtención de Credenciales de Prueba y Producción
En el menú lateral de su aplicación dentro de Mercado Pago Developers encontrará dos conjuntos de claves:

| Tipo de Credencial | Entorno | Uso Recomendado | Formato de Token |
| :--- | :---: | :--- | :--- |
| **Credenciales de Prueba** | Sandbox | Ensayos de cajeros, capacitaciones y pruebas sin dinero real. | `TEST-...` |
| **Credenciales de Producción** | En Vivo (Live) | Facturación diaria oficial y cobros comerciales con dinero real. | `APP_USR-...` |

Copie los siguientes dos valores obligatorios:
* **Access Token**: Token privado que autoriza la creación de preferencias de cobro.
* **Public Key**: Llave pública del comercio para identificación de pasarela.

---

## 3. Activación y Configuración Paso a Paso (Rol MASTER)
La configuración de pasarelas de pago está restringida por control de acceso RBAC. Únicamente el usuario **MASTER** posee autorización técnica para ingresar credenciales.

### Paso 1: Inicio de Sesión Master
1. Abra JustiMobile en su navegador o dispositivo móvil.
2. Inicie sesión con la credencial del superusuario Master:
   * **Email**: `glrd4726ml@gmail.com`
   * **Contraseña**: la entrega el administrador del sistema (no se documenta aquí)

### Paso 2: Acceso a la Consola de Control Master
1. En la barra superior, presione el botón **Master** (o acceda a la vista **Control Master**).
2. Desplácese hasta la tarjeta **"Pasarela Mercado Pago (QR Dinámico & APIs de Cobro)"**.

### Paso 3: Configuración de Parámetros de Pasarela
Complete los siguientes campos del formulario:
1. **Habilitar cobro con Mercado Pago en POS**: Active el interruptor (quedará en color azul/verde). Si este interruptor se apaga, el botón de cobro con QR desaparecerá del mostrador para los cajeros en tiempo real.
2. **Entorno de Operación**:
   * Marque **Modo Sandbox (Pruebas)** para usar tokens `TEST-...`.
   * O marque **Modo Producción** para transacciones comerciales definitivas con tokens `APP_USR-...`.
3. **Access Token**: Pegue el token privado obtenido de Mercado Pago. (Puede pulsar el icono del ojo para revelar u ocultar los caracteres durante la carga).
4. **Public Key**: Pegue la llave pública comercial.
5. **Webhook Secret**: Clave secreta provista por Mercado Pago para validar firmas criptográficas (opcional en fase inicial).
6. **POS ID (Identificador de Caja)**: Asigne un código que identifique al local o terminal (ej. `POS-LOCALES-01` o `POS-CARRERAS-01`).

### Paso 4: Prueba de Conexión en Vivo
1. Antes de guardar, presione el botón **"Probar Conexión con Mercado Pago"**.
2. JustiMobile realizará una petición HTTP directa y segura a los servidores centrales de Mercado Pago (`https://api.mercadopago.com/users/me`).
3. **Resultado Exitoso**: Aparecerá una insignia verde confirmando:
   * **Conexión Verificada: [Nombre o Razón Social del Comercio] (Sitio MLA)**.
4. Si las credenciales fueran incorrectas o estuvieran vencidas, el sistema mostrará una alerta roja detallando el error sin alterar la base de datos.

### Paso 5: Guardado Seguro Zero-Knowledge
1. Presione **"Guardar Configuración de Mercado Pago"**.
2. Los datos quedarán registrados en MongoDB Atlas (`system_settings`) y auditados en `audit_logs`.
3. Por seguridad bancaria, la próxima vez que ingrese al panel, el token se mostrará enmascarado (`APP_USR-****-****-****-a1b2`), imposibilitando el robo visual de credenciales.

---

## 4. Configuración del Webhook IPN (Notificaciones Asíncronas)
Para que Mercado Pago informe la acreditación de pagos de manera asíncrona directamente a los servidores de JustiMobile:
1. En el portal de [Mercado Pago Developers](https://www.mercadopago.com.ar/developers), ingrese a su aplicación y seleccione la pestaña **"Webhooks"** (o **"Notificaciones IPN"**).
2. Configure la siguiente **URL de Producción**:
   ```text
   https://justimobileapi.onrender.com/api/v1/sales/mercadopago/webhook
   ```
3. Seleccione los eventos a notificar:
   * **Pagos (`payments`)**
   * **Órdenes de comerciante (`merchant_order`)**
4. Guarde los cambios. Este endpoint público responderá con HTTP 200 de forma inmediata a cada notificación del procesador.

---

## 5. Guía de Operación en Mostrador para Cajeros (Punto de Venta)

Una vez activada la pasarela por el usuario Master, los cajeros en las sucursales `LOCALES` y `CARRERAS` dispondrán del cobro por QR de forma automática:

### Paso 1: Armado del Carrito de Compra
1. El cajero ingresa a **"Nueva Venta"**.
2. Escanea los suplementos con el lector de código de barras o busca los artículos por código SKU o nombre.
3. Si el cliente cuenta con un descuento de fidelización otorgado por el área de CRM, el sistema lo aplicará automáticamente al ticket.

### Paso 2: Selección del Método de Pago
1. En el casillero **"Forma de Pago"**, el cajero hace clic sobre la opción **"QR mercado pago"**.
2. Aparecerá la insignia azul informando: *"Cobro dinámico con verificación automática en mostrador"*.
3. El cajero presiona el botón principal **"Guardar"** / **"Cobrar Venta"**.

### Paso 3: Despliegue del Modal de Cobro QR Dinámico
1. En la pantalla del cajero se despliega automáticamente el **Modal de Cobro Dinámico Mercado Pago**:
   * **Monto a Cobrar**: Muestra el total exacto en pesos argentinos (ej. `$48,500.00`).
   * **Código QR Único**: Generado al instante para esta transacción con referencia única `MP-YYYYMMDD-HEX6`.
   * **Contador de Sondeo en Vivo**: Muestra la leyenda *"Esperando pago del cliente..."* con un indicador animado.
2. El cajero gira la pantalla de la tablet o celular para que el cliente pueda escanear el código QR.

### Paso 4: Pago por parte del Cliente
1. El cliente abre su aplicación bancaria o billetera virtual favorita (**Mercado Pago, MODO, Cuenta DNI, BNA+, Ualá**, etc.).
2. Escanea el código QR de la pantalla.
3. En su teléfono ya figurará el monto exacto y el nombre de fantasía del comercio.
4. El cliente selecciona su medio preferido (saldo en cuenta, tarjeta de débito o crédito) y confirma el pago.

### Paso 5: Acreditación y Cierre Automático
1. En un lapso de 1 a 3 segundos tras el pago del cliente, JustiMobile detecta la acreditación bancaria.
2. El modal se ilumina en color verde con el mensaje de éxito: **"¡Pago Acreditado! Referencia #..."**.
3. El sistema procesa la venta en una transacción atómica (ACID):
   * Guarda el ticket de venta en la base de datos con el ID de transacción de Mercado Pago.
   * Descuenta las unidades vendidas del stock (Kardex).
   * Si había descuento CRM de 1 solo uso, lo marca como consumido.
   * Acumula el dinero en el arqueo del cajero dentro del rubro *Cobros por QR Mercado Pago*.
4. **Mecanismo de Respaldo Manual**: Si el cliente ya efectuó el pago y la red 4G del local presentara intermitencias, el cajero puede pulsar el botón **"Confirmar pago en mostrador"** para continuar sin retener al cliente.

---

## 6. Arqueo de Caja y Conciliación Contable (Tesorería)

Al finalizar la jornada laboral:
1. El cajero ingresa a **Tesorería** → **"Cajas (Consulta)"** y presiona **"Arqueo / Cerrar"**.
2. El sistema desglosa los ingresos por medio de pago:
   * **Efectivo Físico**: Dinero que debe estar físicamente en el cajón de mostrador.
   * **Cobros QR Mercado Pago**: Dinero que ingresó directamente a la cuenta digital de Mercado Pago.
   * **Tarjetas y Canjes**: Rubros auditados por separado.
3. El cajero solo declara el efectivo en mano, evitando confusiones o descalces entre dinero físico y transferencias virtuales.
4. El Administrador o Master puede consultar en cualquier momento la pestaña **"Ventas (Auditoría)"** y filtrar por método de pago para conciliar los cobros contra las liquidaciones y transferencias bancarias de Mercado Pago.

---

## 7. Preguntas Frecuentes y Resolución de Incidencias (Troubleshooting)

### ¿Qué ocurre si la prueba de conexión falla con error 401 o 403?
* Verifique que el **Access Token** comience con `APP_USR-` si seleccionó Modo Producción, o con `TEST-` si seleccionó Modo Sandbox.
* Asegúrese de no haber copiado espacios en blanco al inicio o al final de la clave.
* Compruebe que la aplicación en Mercado Pago Developers no esté bloqueada ni dada de baja.

### ¿Qué sucede si se interrumpe la conexión a internet en medio de un cobro QR?
* Para generar el código QR dinámico de Mercado Pago se requiere conexión a internet (Wi-Fi o red móvil 4G/5G).
* Si el local se encuentra totalmente sin internet, el cajero debe utilizar el **Modo Offline Parcial** de JustiMobile seleccionando la forma de pago **Efectivo**, la cual continuará funcionando sin conexión y emitirá comprobantes provisionales `OFF-YYYYMMDD-XXXXXX`.

### ¿Puedo cambiar las credenciales de Mercado Pago sin detener las ventas?
* Sí. El superusuario Master puede actualizar los tokens o alternar entre Sandbox y Producción en cualquier momento desde **Control Master**. El cambio impacta en menos de 50 milisegundos en todas las cajas abiertas sin requerir reiniciar la aplicación.
