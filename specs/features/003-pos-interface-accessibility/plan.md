# Plan: Mejoras de accesibilidad y consistencia visual del POS

## Estrategia

Aplicar cambios pequeños en componentes existentes, agrupados por tipo de problema. Preservar flujo de venta y contratos. Tras cada grupo, ejecutar pruebas mobile y comprobar navegación por teclado antes de continuar.

## Alcance incluido

- Etiquetas, nombres y autocompletado de controles de entrada.
- Nombres accesibles de botones de solo ícono.
- Anuncios de estados asíncronos y semántica del modal QR.
- Encabezados semánticos de las dos vistas POS.
- Movimiento reducido, transiciones explícitas, microcopy y formateo localizado.

## Alcance excluido

- Cambios funcionales o visuales ajenos al módulo POS.
- Cambios backend, API, modelos, DTO, persistencia, caja o reglas de cálculo.
- Incorporación de dependencias o un nuevo runner E2E.
- Corrección de hallazgos de otras áreas del repositorio.

## Archivos previstos

### POS

- `apps/mobile/src/modules/pos/NuevaVentaView.tsx`
- `apps/mobile/src/modules/pos/VentasPorUsuarioView.tsx`
- `apps/mobile/src/modules/pos/components/MercadoPagoQrModal.tsx`
- `apps/mobile/src/modules/pos/components/PosCartDesktopTable.tsx`
- `apps/mobile/src/modules/pos/components/PosCartMobileList.tsx`
- `apps/mobile/src/modules/pos/components/PosCustomerAutocomplete.tsx`
- `apps/mobile/src/modules/pos/components/PosCustomerCrmBadge.tsx`
- `apps/mobile/src/modules/pos/components/PosCustomerHeader.tsx`
- `apps/mobile/src/modules/pos/components/PosDiscountControl.tsx`
- `apps/mobile/src/modules/pos/components/PosGeneralDiscountBar.tsx`
- `apps/mobile/src/modules/pos/components/PosOfflineBanner.tsx`
- `apps/mobile/src/modules/pos/components/PosPaymentActionBar.tsx`
- `apps/mobile/src/modules/pos/components/PosPaymentDesktopTable.tsx`
- `apps/mobile/src/modules/pos/components/PosPaymentMobileForm.tsx`
- `apps/mobile/src/modules/pos/components/PosPaymentSection.tsx`
- `apps/mobile/src/modules/pos/components/PosProductSearchBar.tsx`
- `apps/mobile/src/modules/pos/components/PosReceiptAlert.tsx`
- `apps/mobile/src/modules/pos/components/PosReceiptMetaFields.tsx`
- `apps/mobile/src/modules/pos/components/PosTotalsStrip.tsx`
- `apps/mobile/src/modules/pos/components/SalesFilterBar.tsx`
- `apps/mobile/src/modules/pos/components/SalesHistoryDesktopTable.tsx`
- `apps/mobile/src/modules/pos/components/SalesHistoryMobileList.tsx`

### Estilos y pruebas

- `apps/mobile/src/index.css` — estilos compartidos usados por botones POS.
- Pruebas existentes bajo `apps/mobile/src/__tests__/`, ampliándolas solo para comportamiento nuevo que sea comprobable con el runner actual.

Los archivos concretos pueden reducirse si una inspección durante la implementación confirma que un hallazgo ya está resuelto o que el patrón compartido cubre el caso.

## Secuencia de implementación

1. **Controles y nombres accesibles**
   - Asociar etiquetas usando `htmlFor`/`id` o wrapping semántico.
   - Añadir `name` y una política `autoComplete` explícita a los campos pertinentes.
   - Etiquetar acciones solo con ícono y controles de tabla/móvil.
2. **Estados y diálogo QR**
   - Aplicar `aria-live`/`role` apropiado a estados asíncronos.
   - Completar semántica de diálogo, Escape, foco inicial/retorno y contención del scroll.
3. **Semántica de página**
   - Convertir títulos de pantalla en encabezados con nivel correcto.
4. **Movimiento y transiciones**
   - Aplicar alternativas para `prefers-reduced-motion`.
   - Reemplazar `transition-all` por las propiedades necesarias en clases y CSS compartido.
5. **Contenido y localización**
   - Uniformar puntos suspensivos en estados y placeholders.
   - Reutilizar utilidades existentes para moneda y fecha; evitar formatos directos inconsistentes.
6. **Revisión de modularidad**
   - Mantener soluciones en componentes actuales cuando sean simples.
   - Extraer un helper solo si reduce duplicación real sin crear abstracción innecesaria.

## Validación

### Automatizada

```powershell
npm --prefix apps/mobile test
npm --prefix apps/mobile run typecheck
npm --prefix apps/mobile run build
```

Usar primero pruebas focalizadas existentes si el runner permite seleccionar el archivo. No instalar herramientas nuevas para esta feature sin justificarlo en una actualización del plan.

### Manual

- Recorrer los controles afectados solo con teclado y confirmar foco visible, orden lógico y operación de acciones.
- Verificar nombres accesibles y anuncios de estado con lector de pantalla disponible.
- Activar `prefers-reduced-motion` y confirmar ausencia de animación no esencial.
- Probar modal y formularios en viewport móvil y escritorio, tema claro y oscuro.
- Confirmar que pago, venta, sincronización offline y reintento AFIP conservan su flujo.

## Modularidad y compatibilidad

- Reutilizar `formatPesos` y helpers de fecha existentes cuando sean adecuados.
- Evitar duplicar atributos o reglas de accesibilidad mediante abstracciones prematuras.
- No modificar llamadas API, contratos, transacciones, idempotencia, permisos ni almacenamiento offline.
- No actualizar README salvo que cambien capacidades, configuración o instrucciones de operación.

## Riesgos y mitigaciones

- **Anuncios excesivos:** usar regiones vivas solo para cambios relevantes y escoger `polite`/`alert` de acuerdo con urgencia.
- **Pérdida de contexto en campos:** comprobar la relación etiqueta-control en escritorio, móvil y tablas.
- **Regresión del diálogo:** validar cierre, foco y scroll en pantalla pequeña antes de integrar.
- **Cambio de formato de importes:** reutilizar el helper actual y verificar precisión/valores frente a pruebas existentes.
- **Aumento de alcance:** no corregir componentes ajenos al POS en esta feature.

## Reversión

Revertir de forma independiente los cambios de accesibilidad, estilos o presentación que causen regresiones, preservando la estructura SDD. No se requieren migraciones ni reversión de datos.
