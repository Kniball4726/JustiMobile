# Plan: Sistema visual operativo para la PWA

## Estrategia

Implementar el rediseño de forma incremental, empezando por tokens y shell compartido para reducir divergencia entre dominios. Después, actualizar navegación, login e inicio; finalmente aplicar los patrones a formularios, listados y estados de los módulos. Mantener el comportamiento funcional y validar cada grupo en viewport móvil y escritorio, tema claro y oscuro.

Antes de editar componentes, inventariar su uso compartido, revisar el estado actual por rol y confirmar disponibilidad/licencia de las fuentes locales.

## Alcance incluido

- Tokens de color, tipografía, superficies, bordes, foco, espaciado y movimiento en estilos compartidos.
- Shell, header, navegación desktop/mobile, drawer, estado de red, login y home.
- Aplicación del sistema visual a POS, CRM, productos, inventario, tesorería, BI, usuarios y Master.
- Correcciones directamente relacionadas de jerarquía semántica, etiquetas/nombres accesibles, foco, contraste, movimiento reducido y áreas seguras.
- Validación responsive, automatizada y manual, y actualización de documentación pertinente.

## Alcance excluido

- Backend, API, DTO, OpenAPI, base de datos, migraciones y contratos.
- Reglas de negocio, permisos, multi-tenancy, pagos, caja, valores monetarios y persistencia offline.
- Cambios de identidad comercial, branding configurable por tenant o nuevas capacidades.
- Incorporación de una librería UI, sistema de diseño externo o dependencia npm para fuentes sin justificación.
- Rediseñar de forma independiente pantallas no principales que no compartan componentes ni patrones con el alcance definido.

## Archivos y módulos previstos

### Base visual y shell

- `apps/mobile/src/index.css`
- `apps/mobile/src/App.tsx`
- `apps/mobile/src/components/navigation/`
- `apps/mobile/src/components/JustiFooter.tsx`
- `apps/mobile/src/components/help-bot/components/HelpBotFab.tsx` — solo para asegurar convivencia con navegación fija y área segura.
- `apps/mobile/src/modules/auth/LoginView.tsx`
- `apps/mobile/src/modules/home/`

### Módulos de producto

- `apps/mobile/src/modules/pos/`
- `apps/mobile/src/modules/crm/`
- `apps/mobile/src/modules/products/`
- `apps/mobile/src/modules/inventory/`
- `apps/mobile/src/modules/treasury/`
- `apps/mobile/src/modules/bi/`
- `apps/mobile/src/modules/users/`
- `apps/mobile/src/modules/master/`

### Recursos, pruebas y documentación posibles

- `apps/mobile/public/fonts/` o el directorio de recursos estáticos existente para WOFF2 y licencia, sujeto a inspección.
- Pruebas existentes bajo `apps/mobile/src/__tests__/`, ampliadas solo para comportamiento nuevo que el runner actual pueda verificar.
- `README.md` únicamente si la feature añade configuración, capacidades, comandos o instrucciones operativas que deban conocer usuarios/desarrolladores.

La lista es una previsión; debe ajustarse durante la inspección de dependencias entre componentes y sin incluir cambios ajenos al sistema visual.

## Fases de implementación

1. **Inventario y línea base**
   - Capturar el estado visual actual del login y pantallas principales disponibles.
   - Identificar componentes compartidos, colores repetidos, estilos dark-mode y tamaños de texto/controles.
   - Registrar vistas y roles que requieren cuenta de prueba.
   - Confirmar los archivos de fuente y la licencia antes de integrarlos.
2. **Tokens y componentes base**
   - Definir tokens semánticos para paleta, superficies, tipografía, borde, foco y estados.
   - Servir IBM Plex Sans/Mono localmente con licencia incluida.
   - Consolidar estilos de botones, campos, filtros, tarjetas, tablas/listas y alertas sin borrar variantes justificadas por dominio.
   - Reducir remapeos globales de clases arbitrarias en modo oscuro y migrar componentes alcanzados a tokens.
3. **Shell y navegación responsive**
   - Alinear header, menús desktop, drawer, barra inferior, selector de tenant y badge offline.
   - Marcar semánticamente destino actual y estados desplegados.
   - Incorporar safe area para navegación inferior y comprobar que el contenido no quede cubierto.
   - Preservar destinos, permisos y rutas por rol.
4. **Login e inicio operativo**
   - Ajustar proporción de marca/formulario y jerarquía visual del login.
   - Normalizar títulos semánticos y alineación de las pantallas principales.
   - Reorganizar Inicio para priorizar estado y acción de caja por rol sin cambiar accesos existentes.
5. **Aplicación por dominios**
   - Migrar patrones visuales y tema claro/oscuro en POS, CRM, productos, inventario, tesorería, BI, usuarios y Master.
   - Mantener la densidad necesaria en tablas y cifras; evitar reducir textos esenciales por debajo de un tamaño legible.
   - Revisar modales, filtros, estados vacíos, errores, carga y offline.
6. **Accesibilidad, movimiento y refinamiento**
   - Verificar nombres accesibles, jerarquía de encabezados, navegación por teclado y foco visible.
   - Aplicar `prefers-reduced-motion` a animaciones no esenciales fuera de las áreas ya cubiertas.
   - Medir contraste de combinaciones de tokens y ajustar variantes, no texto o datos financieros.
   - Refactorizar componentes repetidos solo cuando la extracción reduzca duplicación sin crear abstracciones monolíticas.
7. **Verificación y cierre**
   - Ejecutar tests mobile, typecheck y build.
   - Verificar manualmente viewport, temas, teclado y flujos autenticados disponibles.
   - Documentar capturas, resultados, límites de acceso, refactorización y riesgos en `execution.md`.
   - Actualizar README solo si se cumple alguno de los criterios de documentación viva de la constitución.

## Validación

### Automatizada

```powershell
npm --prefix apps/mobile test
npm --prefix apps/mobile run typecheck
npm --prefix apps/mobile run build
```

Ejecutar pruebas focalizadas existentes primero cuando el runner permita seleccionarlas. Añadir pruebas solo para comportamiento nuevo que pueda probarse de forma fiable con la infraestructura actual; no incorporar un runner DOM/E2E como parte de esta feature sin justificarlo.

### Visual y manual

- Probar resoluciones de 320×720, 375×812, 390×844, 768×1024, 1280×800 y 1440×900.
- Recorrer login, Inicio, POS, Clientes, Productos, Tesorería, BI, Usuarios y Master en los roles disponibles.
- Comprobar tema claro y oscuro, evitando texto invisible y colores de superficie inconsistentes.
- Revisar caja abierta/cerrada, acción bloqueada, estados online/offline y ventas pendientes.
- Probar navegación por teclado, foco en drawer/diálogos, nombres accesibles y `prefers-reduced-motion`.
- Verificar que la barra móvil respeta safe area y no oculta formularios, acciones o contenido desplazable.
- Medir contrastes AA en los pares de tokens utilizados.
- Confirmar ausencia de desbordamiento horizontal y revisar capturas antes/después en las pantallas accesibles.

Si no hay cuentas de prueba autenticadas, validar la pantalla pública y documentar por módulo/rol qué casos quedan sin validar; no inferir resultados visuales a partir del código solamente.

## Modularidad y compatibilidad

- Mantener tokens en el nivel compartido y las decisiones específicas del dominio dentro de sus módulos.
- No concentrar condiciones de todos los roles/módulos en un único componente de presentación.
- Reutilizar componentes existentes o extraer componentes pequeños cuando su uso compartido sea comprobable.
- Mantener la lógica de negocio y autorización separada de estilos y componentes.
- No cambiar contratos, navegación funcional, formato de importes, reglas de caja, pagos ni sincronización offline.
- Evitar eliminar estilos existentes hasta confirmar que ningún componente fuera del alcance los consume.

## Riesgos y mitigaciones

- **Alcance transversal amplio:** dividir por fases y dominios; registrar cobertura y pendientes, evitando cambios oportunistas.
- **Regresiones por tokens globales:** migrar gradualmente, comprobar tema claro/oscuro y revisar selectores con alta especificidad.
- **Cambio de tipografía/licencia:** servir fuentes localmente, verificar licencia y fallar explícitamente si los recursos no pueden validarse.
- **Diferencias entre roles:** probar navegación y estado inicial con cuentas de prueba por rol; no modificar matrices de permisos.
- **Cambios de densidad:** preservar legibilidad de datos financieros y probar móvil estrecho sin comprimir controles críticos.
- **Pruebas autenticadas no disponibles:** registrar limitación y no dar por aceptados los flujos que no se observaron.
- **Colisión con POS ya accesibilizado:** conservar los cambios de la feature `003-pos-interface-accessibility` y extender tokens sin regresión.

## Reversión

Los cambios deben poder revertirse por grupo coherente (tokens, shell y dominio) sin alterar datos ni contratos. Si un token global provoca regresiones, restaurar la variante previa del componente afectado y registrar la excepción antes de continuar la migración.
