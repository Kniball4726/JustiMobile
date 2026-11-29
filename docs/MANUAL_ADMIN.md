# Manual Operativo — Rol ADMIN (Administrador General)
**Sistema JustiMobile POS & CRM**  
*Plataforma SaaS Multi-Tenant — Gestión y Supervisión Comercial*

---

## 1. Identificación y Acceso al Sistema
* **Rol en el Sistema**: `ADMIN`
* **Nivel de Privilegios**: Nivel 1 (Gestión operativa integral de productos, precios, operadores, sucursales y auditoría comercial).
* **Credencial por Defecto**:
  * **Email**: `admin@justimobile.com`
  * **Contraseña**: la entrega el administrador del sistema (no se documenta aquí)
* **Acceso Web / Móvil**: Acceso automático al **Dashboard Administrativo** al iniciar sesión.

---

## 2. Responsabilidades Principales
El **ADMIN** es el responsable de la administración comercial del negocio. Se encarga de mantener actualizados los precios de venta del catálogo comercial, dar de alta nuevos productos, asignar la sucursal de trabajo de los cajeros y operadores CRM, y supervisar o cerrar los arqueos de caja y ventas de ambas sucursales (`LOCALES` y `CARRERAS`).

---

## 3. Guía de Operaciones por Módulo

### 3.1. Dashboard de Inteligencia de Negocios (BI Analytics) y Supervisión
Al ingresar al sistema o hacer clic en **"Dashboard BI"** en la barra superior, el Administrador accede a una consola ejecutiva avanzada dividida en dos vistas estratégicas:

#### A. Pestaña "Inteligencia de Negocios (BI)"
Proporciona analítica comercial profunda y métricas de toma de decisiones en tiempo real:
1. **Filtros Temporales y por Sucursal**:
   * **Ventanas de Tiempo**: Alterne con un solo clic entre **Hoy**, **7 Días**, **30 Días** o **Histórico Completo**.
   * **Aislamiento por Sucursal**: Filtre métricas para **Todas las Sucursales**, exclusivamente **LOCALES** o exclusivamente **CARRERAS**.
2. **Tarjetas de KPIs Ejecutivos**:
   * **Facturación Neta**: Dinero recaudado en el período, volumen de tickets y total de unidades físicas despachadas.
   * **Ticket Promedio (AOV - Average Order Value)**: Importe medio facturado por cliente y promedio de suplementos por ticket.
   * **Flujo Operativo Neto**: Facturación neta deducidos los gastos y egresos de mostrador reportados por los vendedores en caja.
   * **Adopción CRM (Fidelización)**: Porcentaje de ventas donde se aprovechó un descuento de fidelización y monto total bonificado.
   * **Ratio de Cobro Digital / Bancarizado**: Porcentaje de ventas cobradas mediante QR Mercado Pago y Tarjetas vs. Efectivo billetes.
3. **Gráfico Interactivo de Tendencia Diaria**:
   * Gráfico de barras responsivo que ilustra la evolución diaria de la recaudación.
   * Diferenciación de colores en vivo por sucursal (**Azul `#1B5E91` para LOCALES** y **Púrpura `#8B5CF6` para CARRERAS**).
   * Al posar el mouse sobre cualquier día, despliega un tooltip interactivo con el desglose exacto de pesos y tickets de ambas sedes.
4. **Mix de Cobranza & Canales de Pago**:
   * Barras de participación porcentual y montos acumulados discriminados por: **Efectivo**, **QR Mercado Pago**, **Tarjeta Débito / Crédito**, **QR Sport Club** y **Canjes**.
5. **Top Suplementos Más Vendidos (Ranking)**:
   * Tabla con podio olímpico (🥇, 🥈, 🥉) ordenada por recaudación total generada.
   * Muestra SKU, nombre comercial del suplemento, unidades despachadas y porcentaje de aporte a la facturación total.
6. **Benchmark Comparativo de Red (LOCALES vs. CARRERAS)**:
   * Barra de contribución porcentual al negocio.
   * Tarjetas cara a cara con facturación acumulada, cantidad de ventas y ticket promedio de cada local.
7. **Leaderboard de Vendedores / Cajeros**:
   * Ranking de productividad individual con nombre del operador, sucursal, total de tickets cerrados, facturación y ticket promedio.
8. **Exportación Ejecutiva a Excel / CSV**:
   * El botón **"Exportar Excel"** descarga al instante un archivo `.csv` formateado en UTF-8 con todos los KPIs, tablas y benchmarks listos para gerencia o contabilidad.

#### B. Pestaña "Cajas Activas & Egresos" (Supervisión Operativa)
Permite auditar el estado físico de los puntos de venta en tiempo real:
* **Monitor de Cajas Abiertas**: Tarjetas en vivo de cada vendedor con sucursal, fecha/hora de apertura y saldo actual acumulado en el cajón.
* **Cierre Administrativo Forzado**: Botón **"Cerrar Caja"** en cada tarjeta para realizar arqueos y cierres remotos inmediatos ante ausencias o cambios de turno.
* **Control de Gastos de Mostrador**: Tabla con los últimos gastos menores declarados por los cajeros (categoría, detalle, importe y cajero responsable).

### 3.2. Gestión de Catálogo y Modificación de Precios (CRUD)
Para ajustar los precios de venta al público o cargar nuevos artículos:
1. Haga clic en **"Productos"** en la barra superior o en el botón **"Catálogo y Precios"** del panel.
2. **Modificación Rápida de Precio**:
   * Busque el artículo por Nombre, SKU o Código de Barras en el buscador.
   * Haga clic en el botón azul **"Precio"** de la fila del producto.
   * Escriba el nuevo valor de venta en pesos (ej. `$18.500`) y opcionalmente el costo de compra.
   * Presione **"Guardar Precio"**. El cambio impacta inmediatamente en la base de datos de MongoDB Atlas y se sincroniza al instante con el POS.
3. **Alta de Nuevo Producto**:
   * Presione el botón **"+ Nuevo Producto"**.
   * Ingrese: Nombre del artículo, Código SKU, Código de barras (EAN), Categoría, Precio de venta, Costo, Stock inicial y Alerta de stock mínimo.
   * Presione **"Guardar Producto"**.
4. **Desactivación / Reactivación**:
   * Mediante el botón de encendido (**Power**) puede dar de baja un producto descontinuado o reactivarlo activando la casilla *"Ver Inactivos"*.

### 3.3. Administración de Operadores y Asignación de Sucursal
El campo sucursal de los vendedores y usuarios CRM está estrictamente bloqueado para evitar que facturen en una sucursal equivocada. La asignación depende exclusivamente del Administrador:
1. Haga clic en **"Operadores"** en la barra superior.
2. **Crear Nuevo Usuario**:
   * Ingrese Nombre completo, Correo electrónico y Contraseña inicial.
   * Seleccione el Rol: `CASHIER` (Cajero/Vendedor) o `CRM` (Operador de Clientes).
   * Asigne la Sucursal obligatoria: **`LOCALES`** o **`CARRERAS`**.
   * Presione **"Registrar Operador"**.
3. **Cambiar Sucursal a un Operador Existente**:
   * En la tabla de operadores registrados, ubique al usuario.
   * En la columna **Sucursal Asignada**, seleccione del desplegable `LOCALES` o `CARRERAS`. El sistema actualizará el permiso del usuario inmediatamente.

### 3.4. Auditoría de Ventas por Usuario
Permite revisar con precisión qué vendió cada cajero y conciliar tickets:
1. Haga clic en **"Ventas por Usuario"**.
2. Filtre por Fecha, Vendedor o Sucursal.
3. Consulte el detalle de cada ticket: cliente, artículos, descuentos aplicados y medio de pago.
4. Presione **"Exportar a Excel"** para descargar el archivo `.csv` conciliatorio.

### 3.5. Auditoría de Tesorería, Cajas y Arqueo Contable
En el módulo de **Tesorería**, el Administrador cuenta con supervisión completa:
1. **Filtros Interactivos**:
   * **Usuario**: Filtre por cualquier operador o visualice `(todos)`.
   * **Sucursal**: Alterne entre `LOCALES` y `CARRERAS`.
   * **Tipo Caja**: Seleccione `Ventas Sucursal` o `Caja Consolidada`.
   * **Estado**: Filtre entre cajas `Abierta` o `Cerrada`.
2. **Cierre y Arqueo de Cajas Abiertas**:
   * Si una caja se encuentra `ABIERTA`, el Administrador puede presionar **"Arqueo / Cerrar"**.
   * El modal desplegará:
     * **Desglose de Ventas por Método de Pago**: Totales cobrados en Efectivo, Tarjeta Débito/Crédito, QR Mercado Pago, QR Sport Club y Canjes.
     * **Conciliación de Efectivo en Cajón**: Saldo inicial + Cobros en Efectivo + Ingresos extraordinarios - Egresos/Gastos = **Efectivo Teórico Esperado**.
     * **Declaración Física**: Conteo de billetes físicos ingresados.
     * **Diferencia de Arqueo en Tiempo Real**: Notifica automáticamente si la caja está cuadrada, o si existe sobrante o faltante.
   * Al confirmar el cierre, la caja pasa a estado `CERRADA` y el contador de ventas activas del vendedor se reinicia a `$0.00` para el siguiente turno.
3. **Consulta de Cierres Históricos ("Ver Arqueo")**:
   * En cualquier caja con estado `CERRADA`, presione el botón **"Ver Arqueo"** para auditar el resumen congelado e inmutable del cierre realizado.

---

## 5. Asistente JustiBot (Ayuda Guiada en Pantalla)

En la esquina inferior derecha de la pantalla se encuentra disponible el botón flotante del **Asistente JustiBot** (`🤖 Ayuda`).

### Guías Paso a Paso para Administradores:
* **Interpretación del Dashboard de Inteligencia de Negocios**: Cómo analizar las métricas en tiempo real, el ticket promedio, los desgloses por sucursal y la tendencia de los últimos 7 días.
* **Cierre Administrativo Forzado**: Procedimiento para auditar y cerrar cajas abiertas de turnos anteriores o de operadores ausentes.
* **Actualización de Precios de Catálogo**: Edición segura de precios unitarios con sincronización automática e inmediata hacia todos los terminales POS.
* **Reasignación de Sucursales de Operadores**: Modificación de accesos entre `LOCALES` y `CARRERAS`.
* **Auditoría de Ventas por Usuario**: Inspección detallada de comprobantes y recaudación por cajero.
