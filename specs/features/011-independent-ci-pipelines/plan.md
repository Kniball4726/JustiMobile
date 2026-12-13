# Plan: CI independiente para backend y mobile

## Archivos

- apps/backend/.github/workflows/ci.yml
- apps/mobile/.github/workflows/ci.yml
- specs/features/011-independent-ci-pipelines/*

## Implementacion

1. Crear CI backend sin submodulos.
2. Crear CI mobile sin submodulos.
3. Validar YAML.
4. Ejecutar los comandos equivalentes localmente.
5. Documentar que los cambios deben confirmarse y enviarse a cada repositorio antes de activar el workflow.
