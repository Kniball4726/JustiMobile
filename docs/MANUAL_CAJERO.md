# Manual Operativo — Rol CAJERO / VENDEDOR (POS)



**Sistema JustiMobile POS & CRM**
*Plataforma SaaS Multi-Tenant — Operación de Punto de Venta (POS)*

---

## 1. Identificación y Acceso al Sistema

* **Rol en el Sistema**: `CASHIER`
* **Nivel de Privilegios**: Nivel 2 (Operación de venta en mostrador, facturación, apertura y cierre de turno de caja con arqueo).
* **Credencial por Defecto**:
  * **Email**: `daniel@justimobile.com`
  * **Contraseña**: la entrega el administrador del sistema (no se documenta aquí)
* **Sucursal de Operación**: Bloqueada a la sucursal asignada por el Administrador (`LOCALES` o `CARRERAS`). El cajero no puede alterar este valor.

---

## 2. Flujo Completo del Turno de Trabajo (Paso a Paso)

```
[1. Ingreso con Credenciales] 
       ↓
[2. Apertura de Caja (Turno "Ventas Sucursal")] 
       ↓
[3. Venta en Mostrador (Escanear productos + Cobrar)]
       ↓
[4. Registro de Gastos de Mostrador (Si los hubiera)]
       ↓
[5. Arqueo Físico y Cierre de Caja al Fin del Turno]
```

---

## 3. Guía Paso a Paso de las Operaciones

### Paso 1: Apertura de Caja al Iniciar el Turno

Para poder cobrar en el Punto de Venta, es requisito obligatorio tener una caja abierta:

1. Inicie sesión en la aplicación.
2. Diríjase a **Tesorería** → pestaña **"Abrir Nueva Caja"** *(o presione el botón de "Apertura Rápida" si entra directamente a Nueva Venta)*.
3. Tipo de Caja: Seleccione **Ventas Sucursal**.
4. Sucursal: Verá su sucursal asignada (`LOCALES` o `CARRERAS`) bloqueada automáticamente.
5. Observaciones: Ingrese una nota opcional (ej. *"Apertura turno mañana"*).
6. Presione **"Guardar"**. La barra superior mostrará el indicador en verde confirmando que la caja está abierta y habilitada para facturar.

---

### Paso 2: Realizar una Venta en Mostrador

Vaya a **"Nueva Venta"** en la barra superior o en el menú inferior móvil.

#### 2.1. Selección del Cliente

* **Caso A — Consumidor Final (Venta Rápida)**:
  * Si el cliente no está registrado ni tiene descuentos, pulse la opción *"Consumidor Final"* o déjelo por defecto.
* **Caso B — Cliente Registrado con Descuento CRM**:
  * Escriba el nombre o correo del cliente en el campo de búsqueda (ej. *"Alejandro"*).
  * Si el cliente tiene un descuento de fidelización otorgado por el área de CRM, el sistema mostrará el cartel verde: **"XX% ACTIVO (1 solo uso)"**.
  * Mantenga la casilla *"Aplicar descuento CRM"* tildada para que el descuento se deduzca del total automáticamente.

#### 2.2. Agregar Productos al Carrito

* **Lector de Código de Barras / Cámara**:
  * Escanee la etiqueta EAN-13 del envase con la pistola lectora o presione el botón de la cámara para usar el escáner móvil.
* **Búsqueda por Código SKU o Nombre**:
  * Escriba el código corto en el buscador (ej. `297` o `WHEY-1KG`) y presione Enter o seleccione de la lista sugerida.
* **Ajustar Cantidades y Precios**:
  * En la lista del carrito, use los botones `+` o `-` para modificar la cantidad solicitada.
  * Si es necesario aplicar una bonificación especial por artículo o general, use los botones rápidos (`-5%`, `-10%`, `-15%`, `-20%`) o escriba el porcentaje deseado.

#### 2.3. Cobro y Emisión de Comprobante

1. Verifique el importe final en el recuadro **Total a Cobrar**.
2. Seleccione la **Forma de Pago**:
   * **Efectivo**: Cobro en billetes.
   * **Tarjeta Débito / Crédito**: Cobro por terminal POSNet/Clover (permite elegir el plan de cuotas correspondiente, ej. *Cuota Simple*, *Visa*, *Master*).
   * **QR Mercado Pago**: Cobro dinámico mediante billetera digital integrada con Mercado Pago.
   * **QR Sport Club**: Pago mediante convenio de gimnasio.
   * **Canjes / Diferencia Vuelto**: Liquidación de promociones o canjes autorizados.
3. Seleccione el comprobante: *Nota de Venta*, *Factura B* o *Consumidor Final*.
4. Presione el botón **"Guardar"** / **"Cobrar Venta"**:
   * **Flujo con QR Mercado Pago**:
     * Si seleccionó **QR Mercado Pago**, se desplegará en pantalla el **Modal de Cobro Dinámico Mercado Pago**.
     * El sistema generará al instante un código QR único con el monto exacto a cobrar.
     * Muestre la pantalla al cliente para que escanee con su app de Mercado Pago o cualquier billetera bancaria interoperable.
     * El sistema consulta automáticamente la acreditación cada 3.5 segundos. En cuanto el cliente abona, la pantalla se ilumina en verde con el mensaje **"¡Pago Acreditado!"** y finaliza la venta guardando el comprobante.
     * *Opción de respaldo*: Si el cliente ya pagó y la red demora en responder, el cajero puede pulsar el botón **"Confirmar pago en mostrador"** para continuar sin demoras.
5. El sistema procesará la venta de inmediato de forma atómica (ACID):
   * Descuenta las unidades del inventario en Kardex.
   * Si se aplicó descuento de CRM, lo marca como consumido en este ticket.
   * Suma el importe recaudado al saldo de su caja abierta.

#### 2.4. Modo Offline Parcial (Operación Continua sin Internet)

Si en el local se corta el internet, se cae la red Wi-Fi o la conexión celular 4G fluctúa, **su trabajo no se detiene**:

1. **Detección Automática**: La barra superior cambiará a estado ámbar **`OFFLINE`** y el punto de venta mostrará el aviso *"Modo Offline Parcial Activo"*.
2. **Cobro sin Interrupciones**: El catálogo de productos y precios continúa disponible desde la memoria local. Puede seguir escaneando códigos de barra, agregando suplementos y cobrando con normalidad.
3. **Comprobante Provisional (`OFF-YYYYMMDD-XXXXXX`)**: Al presionar *"Guardar / Cobrar"*, el sistema emite un comprobante provisional offline y actualiza el saldo de su turno para que el arqueo de efectivo no pierda dinero.
4. **Cola de Sincronización Automática**:
   * En cuanto el dispositivo recupera la conexión a internet, JustiMobile **sincroniza automáticamente** las ventas pendientes con MongoDB Atlas en la nube sin duplicar cobros (protegido con clave de idempotencia).
   * También puede forzar el envío en cualquier momento presionando el botón **"Sincronizar ahora"** en la barra superior o en el aviso del POS.

---

### Paso 3: Registro de Gastos de Turno

Si durante su turno debe pagar un gasto menor de mostrador (ej. cadetería, flete, artículos de limpieza):

1. Vaya a **Tesorería** → **"Nuevo Gasto"**.
2. Ingrese el **Importe $** exacto pagado.
3. Seleccione la categoría del gasto (ej. *Gastos Varios Sucursal*, *Insumos y Limpieza*, *Logística*).
4. Escriba el detalle o justificativo (ej. *"Pago envío moto repuesto Pasteur"*).
5. Presione **"Guardar"**. El importe se descontará automáticamente del saldo de su caja para que el arqueo final coincida a la perfección.

---

### Paso 4: Arqueo y Cierre de Caja al Finalizar la Jornada

Al concluir su turno de trabajo, el cajero debe cerrar su caja y realizar el arqueo contable:

1. Diríjase a **Tesorería** → pestaña **"Cajas (Consulta)"**.
2. Ubique su caja con estado **ABIERTA** y presione el botón **"Arqueo / Cerrar"**.
3. Se abrirá el **Modal de Arqueo y Cierre de Caja**:
   * **Desglose de Ventas por Forma de Pago**: Muestra exactamente cuánto cobró en Efectivo, Tarjeta, QR Mercado Pago, QR Sport Club y Canjes, junto con la cantidad de tickets emitidos.
   * **Conciliación de Efectivo en Cajón**: El sistema calcula el saldo teórico de billetes esperados:
     $$
     \text{Efectivo Teórico} = \text{Saldo Inicial} + \text{Ventas en Efectivo} + \text{Ingresos Extraordinarios} - \text{Gastos Registrados}
     $$
   * **Declaración Física del Vendedor**: Cuente los billetes y monedas que tiene físicamente en el cajón de dinero e ingrese el total en el campo **"Efectivo Físico Contado en Cajón ($)"**.
   * **Diferencia de Arqueo en Vivo**:
     * **Caja Cuadrada Exacta ($0.00)**: Fondo coincide a la perfección.
     * **Sobrante (+)**: Hay más billetes en el cajón que los cobros en efectivo registrados.
     * **Faltante (-)**: Falta dinero físico respecto a lo facturado.
   * **Observaciones de Cierre**: Agregue notas aclaratorias del turno o entrega de valores al encargado.
4. Presione **"Confirmar Cierre de Caja"**.
5. **Resultado Inmediato**:
   * La caja pasa a estado **`CERRADA`**.
   * El arqueo queda congelado para auditoría del Administrador.
   * El contador de ventas activas del vendedor se reinicia automáticamente a **`$0.00`** para el próximo turno.

---

## 9. Asistente JustiBot (Ayuda Guiada en Pantalla)

En la esquina inferior derecha de la pantalla (justo sobre la barra de navegación en teléfonos móviles) se encuentra disponible el botón flotante del **Asistente JustiBot** (`🤖 Ayuda`).

### Características principales:
* **100% Offline**: Opera íntegramente en la memoria de la aplicación sin requerir internet ni consumo de saldo o tokens.
* **Guías Paso a Paso para Cajeros**:
  * Apertura rápida de caja física.
  * Cobro con QR dinámico de Mercado Pago y verificación en tiempo real.
  * Procedimiento de contingencia ante cortes de internet (Modo Offline Parcial).
  * Registro de gastos de mostrador o retiros autorizados.
  * Arqueo ciego y cierre de turno.
* **Acceso Directo**: Cada tema incluye un botón de navegación rápida que conduce directamente a la pantalla o módulo correspondiente.
