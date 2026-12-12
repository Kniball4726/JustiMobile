# Plan: sincronización SDD de AGENTS y MEMORY

## Archivos afectados

- AGENTS.md
- MEMORY.md
- specs/features/007-sdd-memory-sync/spec.md
- specs/features/007-sdd-memory-sync/plan.md
- specs/features/007-sdd-memory-sync/execution.md

## Implementación

1. Añadir una sección de memoria operativa al inicio de AGENTS.md.
2. Incorporar MEMORY.md al flujo obligatorio antes y después de implementar.
3. Actualizar MEMORY.md con stack Vite 8, tests backend actuales y estado de CI/CD.
4. Registrar features 005 y 006 y sus riesgos abiertos.
5. Mantener la memoria como resumen y dirigir los detalles a specs/features.

## Validación

- Revisar que AGENTS.md mencione MEMORY.md.
- Revisar que MEMORY.md remita a AGENTS.md y specs/features.
- Verificar que no existan cifras de tests o versiones contradichas.
- No aplica typecheck/build porque no hay código ejecutable modificado.
