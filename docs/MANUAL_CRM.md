# Manual Operativo — Rol CRM (Gestión de Clientes y Fidelización)
**Sistema JustiMobile POS & CRM**  
*Plataforma SaaS Multi-Tenant — Fidelización de Clientes y Descuentos*

---

## 1. Identificación y Acceso al Sistema
* **Rol en el Sistema**: `CRM`
* **Nivel de Privilegios**: Nivel 2 (Fidelización exclusiva de clientes y asignación de descuentos).
* **Credencial por Defecto**:
  * **Email**: `gregory@justimobile.com`
  * **Contraseña**: la entrega el administrador del sistema (no se documenta aquí)
* **Sucursal Asignada**: Bloqueada a la sucursal asignada por el Administrador (`LOCALES` o `CARRERAS`).

---

## 2. Restricciones y Delimitación de Funciones
Por política estricta de seguridad y segregación de funciones comerciales:
* **El usuario CRM NO tiene acceso a realizar ventas ni cobros en caja**.
* **El usuario CRM NO tiene acceso al módulo de tesorería, gastos ni aperturas/cierres de caja**.
* **Su interfaz se enfoca 100% en el padrón de clientes y la fidelización**.

---

## 3. Guía Paso a Paso de las Operaciones

### 3.1. Acceso al Padrón de Clientes
Al iniciar sesión, el usuario CRM ingresa directamente a la pantalla **Clientes (CRM)**.
En esta pantalla podrá visualizar:
* Buscador por Nombre o Correo Electrónico con búsqueda reactiva.
* Filtro para ver **"Solo clientes con descuento activo"**.
* Lista de clientes registrados con su estado de descuento (Disponible / Consumido) y fecha de carga.

---

### 3.2. Carga de un Nuevo Cliente con Descuento de Fidelización
Para dar de alta a un cliente nuevo que recibe un beneficio comercial:
1. Haga clic en el botón azul **"Agregar Cliente"**.
2. Complete los campos del formulario asistido:
   * **Nombres y Apellidos**: Nombre completo del cliente (ej. *"Alejandro Briozzo"*).
   * **Nombre de Usuario y Dominio Enum**:
     * Ingrese únicamente el nombre del correo en el campo de texto (ej. `ale.briozzo`). Si el operador pega un correo completo con `@`, el sistema lo detecta y separa automáticamente.
     * Seleccione el dominio del menú desplegable: **`@gmail.com`**, **`@hotmail.com`**, **`@outlook.com`**, **`@yahoo.com`**, **`@icloud.com`**, **`@live.com`** u **`Otro dominio...`**.
     * **Correo Unificado Bloqueado**: Debajo se proyecta en tiempo real el correo completo consolidado (`ale.briozzo@gmail.com`) en un campo de solo lectura con indicador de formato válido.
   * **Descuento de 1 Solo Uso (0% al 100%)**:
     * **Botones de Acceso Rápido**: Toque directamente sobre los botones **`5%`**, **`10%`**, **`15%`**, **`20%`** o **`25%`** para una carga ultrarrápida en mostrador o celular.
     * **Ingreso Manual**: También puede escribir cualquier porcentaje específico en el recuadro numérico adyacente.
3. **Sucursal Asignada**: El sistema adopta automáticamente su sucursal de pertenencia (`LOCALES` o `CARRERAS`).
4. Presione **"Guardar Cliente"**.
5. El cliente quedará registrado en MongoDB Atlas con su descuento en estado **ACTIVO** y la fecha/hora exacta de asignación.

---

### 3.3. Actualizar o Reasignar Descuento a un Cliente Existente
Si un cliente recurrente ya utilizó su descuento previo y se le desea otorgar un nuevo beneficio de 1 solo uso:
1. Busque al cliente en la lista por nombre o correo.
2. Haga clic en el botón **"Editar % CRM"** (ícono de lápiz).
3. Seleccione el nuevo beneficio tocando cualquiera de los botones de acceso rápido (**`5%`**, **`10%`**, **`15%`**, **`20%`**, **`25%`**) o escriba el porcentaje deseado.
4. Presione **"Guardar Cliente"**.
5. El descuento volverá a estar disponible para que el cajero lo aplique en su próxima compra en el mostrador.

---

### 3.4. Ciclo de Vida del Descuento de 1 Solo Uso
* **Estado ACTIVO (Disponible)**: El cliente tiene el descuento cargado en el sistema listo para ser aprovechado.
* **Estado CONSUMIDO (Usado)**: Cuando el cajero procesa la venta en el mostrador con el cliente seleccionado, el servidor marca el descuento como consumido de forma irreversible y registra el número de comprobante donde se gastó (ej. *"Usado en TKT-20261109-0004"*).
* Esto garantiza que una promoción nunca se aplique dos veces por error.

---

### 3.5. Generar Informe Ejecutivo de Fidelización
1. Presione el botón **"Generar Informe"**.
2. Se desplegará el panel interactivo con métricas consolidadas:
   * Total de clientes en padrón.
   * Clientes con descuentos activos disponibles.
   * Clientes con descuentos consumidos en ventas POS.
   * Promedio de descuento otorgado.
3. El informe permite previsualizar la lista filtrada e imprimirla o guardarla en PDF directamente desde el navegador.

---

### 3.6. Exportar Padrón de Clientes a Excel
1. Presione el botón **"Exportar Excel"**.
2. El sistema descargará un archivo `.csv` compatible con Microsoft Excel y Google Sheets conteniendo:
   * Número interno del cliente.
   * Nombre y Apellido.
   * Correo electrónico.
   * Porcentaje de descuento.
   * Estado del beneficio (DISPONIBLE o CONSUMIDO).
   * Fecha de asignación.
   * Sucursal (`LOCALES` o `CARRERAS`).

---

## 4. Asistente JustiBot (Ayuda Guiada en Pantalla)

En la esquina inferior derecha de la pantalla (justo sobre la barra inferior) se encuentra el botón flotante del **Asistente JustiBot** (`🤖 Ayuda`).

### Guías Paso a Paso para Operadores CRM:
* **Alta de Clientes y Selección Rápida de Dominio**: Cómo usar el selector desplegable de dominios (`@gmail.com`, `@hotmail.com`, etc.) y verificar el correo unificado.
* **Asignación y Renovación de Descuentos**: Uso de los botones de acceso rápido (5%, 10%, 15%, 20%, 25%) y ciclo de vida de un solo uso.
* **Generación de Informes y Exportación**: Filtrado de padrones y descargas para auditoría o campañas de fidelización.
* **Segregación de Funciones**: Explicación de los límites del rol CRM y por qué las operaciones de cobro y caja están reservadas a Cajeros y Administradores.
