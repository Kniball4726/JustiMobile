# Plan: Constitución SDD del repositorio

## Alcance

### Incluido

- Completar `specs/templates/constitution.md`.
- Vincular la constitución desde `AGENTS.md`.
- Actualizar `MEMORY.md` con la estructura SDD.
- Crear los artefactos SDD de esta propia modificación.

### Excluido

- Cambios de comportamiento de backend o mobile.
- Creación de nuevas features de producto.
- Integración del agente Python en CI.
- Automatización de validación de documentos SDD.

## Archivos afectados

- `specs/templates/constitution.md`
- `AGENTS.md`
- `MEMORY.md`
- `specs/features/001-sdd-constitution/spec.md`
- `specs/features/001-sdd-constitution/plan.md`
- `specs/features/001-sdd-constitution/execution.md`

## Estrategia

1. Definir principios normativos y ciclo obligatorio.
2. Referenciar la constitución desde las reglas operativas.
3. Registrar la estructura SDD en la memoria técnica.
4. Revisar consistencia entre documentos.
5. Validar formato Markdown y diff.

## Compatibilidad

No cambia contratos, APIs, datos, configuración ni comandos. Los documentos existentes siguen siendo válidos, pero quedan sujetos a la nueva norma para cambios futuros.

## Riesgos y mitigación

- **Riesgo:** reglas demasiado rígidas para cambios triviales.
  - **Mitigación:** mantener el mismo flujo SDD y permitir omitir README cuando no haya impacto documental.
- **Riesgo:** duplicación entre constitución, `AGENTS.md` y `MEMORY.md`.
  - **Mitigación:** usar la constitución como fuente normativa y mantener los otros archivos como referencias operativas.
- **Riesgo:** documentación no mantenida.
  - **Mitigación:** exigir evidencia y revisión durante cada feature.

## Validación

- Revisar contenido de los cuatro documentos.
- Ejecutar `git diff --check`.
- Confirmar que no se modificaron archivos ejecutables ni artefactos locales.

No aplica ejecutar tests, typecheck o build porque el cambio es exclusivamente documental.
