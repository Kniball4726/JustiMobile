# Constitución de desarrollo de JustiMobile

## Estado

- Versión: 1.0.0
- Vigencia: obligatoria para todo cambio funcional, técnico, arquitectónico o documental que afecte el comportamiento del producto.
- Idioma: español para especificaciones, planes, evidencias y documentación de producto.

## Principios no negociables

### 1. Ningún cambio sin documentación SDD

Todo cambio debe comenzar con una especificación y finalizar con evidencia de ejecución. No se permite implementar una spec, feature, corrección, migración o cambio de arquitectura sin producir los tres artefactos siguientes:

1. `spec.md`: qué debe cambiar, para quién, por qué y cómo se verificará.
2. `plan.md`: cómo se implementará, qué archivos se afectarán y qué riesgos se mitigarán.
3. `execution.md`: qué se ejecutó, qué resultados se obtuvieron y qué pendientes quedaron.

Los artefactos deben ubicarse en:

```text
specs/features/<id>-<slug>/
├── spec.md
├── plan.md
└── execution.md
```

`<id>` debe ser secuencial y `<slug>` debe describir el cambio en kebab-case. Ejemplo: `specs/features/001-offline-reconciliation/`.

### 2. Especificación verificable

Cada `spec.md` debe contener, como mínimo:

- Contexto y problema.
- Actor o usuarios afectados.
- Resultado esperado.
- Requisitos funcionales.
- Requisitos no funcionales cuando aplique.
- Restricciones, compatibilidad y datos afectados.
- Casos límite y escenarios de error.
- Criterios de aceptación observables y verificables.
- Contratos backend/frontend cuando el cambio sea transversal.
- Supuestos explícitos y decisiones pendientes.

No se aceptan requisitos ambiguos, resultados implícitos ni criterios que no puedan comprobarse con tests, comandos, revisión de contrato o evidencia observable.

### 3. Plan antes de implementar

Cada `plan.md` debe contener:

- Alcance incluido y excluido.
- Archivos y módulos afectados.
- Cambios de API, DTO, OpenAPI, persistencia, índices, migraciones y configuración.
- Estrategia de tenancy, autorización, transacciones e idempotencia cuando aplique.
- Estrategia de modularidad y refactorización.
- Pruebas focalizadas y validaciones globales pertinentes.
- Riesgos, compatibilidad y plan de reversión.
- Dependencias nuevas, justificadas y con lockfile actualizado.

Las decisiones ambiguas que afecten comportamiento, seguridad, datos o dinero deben resolverse antes de la implementación.

### 4. Ejecución trazable

Cada `execution.md` debe registrar:

- Cambios realizados por archivo.
- Comandos ejecutados.
- Resultado de tests, typecheck y builds.
- Evidencia de criterios de aceptación.
- Refactorizaciones realizadas.
- Incidentes, desviaciones o decisiones tomadas durante la implementación.
- Riesgos pendientes y trabajo posterior.

No se deben inventar resultados. Si una validación no pudo ejecutarse, debe indicarse el motivo y el riesgo restante.

### 5. Refactorización y modularidad obligatorias

Antes de declarar terminado cualquier cambio, el código afectado debe ser revisado y refactorizado para:

- Mantener responsabilidades claras y separación por dominio.
- Evitar vistas, servicios, controladores o utilidades monolíticas.
- Extraer componentes, hooks, servicios, helpers o lógica de dominio cuando reduzcan acoplamiento y complejidad.
- Reutilizar patrones y helpers existentes antes de duplicar lógica.
- Mantener tipos estrictos y contratos explícitos.
- Evitar funciones largas, efectos secundarios ocultos y dependencias circulares.
- Preservar comportamiento existente salvo cambio deliberado especificado.

La refactorización debe limitarse al alcance necesario para completar el cambio de forma mantenible. No se permite usarla como excusa para rehacer el repositorio completo sin una especificación independiente.

### 6. Documentación viva

El `README.md` debe actualizarse cuando el cambio:

- Modifique instalación, configuración, variables de entorno o comandos.
- Añada, elimine o cambie una capacidad visible del producto.
- Cambie arquitectura, contratos, despliegue o flujo operativo.
- Introduzca una decisión relevante para usuarios o desarrolladores.

Los cambios internos sin impacto documental pueden omitir el README, pero deben quedar documentados en los tres artefactos SDD.

### 7. Calidad y seguridad

Todo cambio debe respetar:

- Aislamiento multi-tenant por `companyId`.
- Autorización server-side y roles existentes.
- Transacciones MongoDB para operaciones financieras, stock, caja, descuentos de un solo uso y anulaciones.
- Idempotencia en operaciones repetibles, especialmente ventas y sincronización offline.
- Validación Zod y `$jsonSchema`/índices DB-First.
- Contrato central de errores.
- Protección de secretos, PII, certificados, webhooks y credenciales.
- Representación monetaria en centavos en backend y conversión explícita en frontend.

### 8. Validación mínima

La validación debe seguir esta secuencia:

1. Ejecutar la prueba más pequeña que cubra el cambio.
2. Ejecutar los tests focalizados del dominio afectado.
3. Ejecutar `npm run typecheck` cuando cambie código ejecutable.
4. Ejecutar `npm run build` cuando cambie código ejecutable.
5. Ejecutar `npm test` cuando el cambio pueda afectar múltiples dominios o contratos compartidos.

Una tarea no se considera terminada hasta que los artefactos SDD estén completos y la evidencia de validación sea reproducible.

## Orden obligatorio del ciclo

```text
Especificación -> Plan -> Implementación -> Refactorización -> Validación -> Ejecución documentada -> README si aplica
```

El artefacto `execution.md` debe crearse al concluir el trabajo y debe reflejar el estado real después de la refactorización final.

## Criterios de aceptación del proceso

- Existe una carpeta de feature para cada cambio.
- `spec.md`, `plan.md` y `execution.md` están presentes y completos.
- Los criterios de aceptación son medibles.
- El plan coincide con los archivos modificados.
- El código afectado fue revisado para modularidad y mantenimiento.
- Las pruebas y builds aplicables pasan.
- El README fue actualizado cuando correspondía.
- No se introdujeron secretos ni artefactos locales.
- Los riesgos abiertos están explícitamente documentados.

## Gobierno y cambios a esta constitución

Toda modificación a esta constitución requiere:

- Una especificación propia.
- Un plan de impacto sobre `AGENTS.md`, `MEMORY.md`, plantillas y flujo de trabajo.
- Una ejecución con evidencia de consistencia.
- Actualización de los documentos que dependan de estas reglas.

La constitución prevalece sobre prácticas informales. Cuando exista conflicto entre una instrucción específica y este documento, se debe detener la implementación, documentar el conflicto y solicitar una decisión antes de continuar.