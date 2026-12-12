# Plan: Reparacion del checkout CI

## Archivos

- .gitmodules
- .github/workflows/ci.yml
- specs/features/009-ci-submodule-checkout/*
- MEMORY.md si cambia el estado operativo

## Implementacion

1. Declarar URLs de los submodulos.
2. Habilitar submodules en checkout.
3. Verificar gitlinks y commits locales.
4. Ejecutar validaciones locales equivalentes a CI.
5. Documentar evidencia.

## Riesgos

- Los repositorios de submodulos deben ser accesibles por GitHub Actions.
- Los commits registrados deben existir en sus repositorios remotos.
