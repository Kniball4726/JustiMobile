# Especificacion: CI independiente para backend y mobile

## Contexto

Backend y mobile son repositorios independientes incluidos como submodulos. Cada uno se despliega por separado y debe tener su propio pipeline de calidad.

## Resultado esperado

El repositorio backend ejecuta sus tests, typecheck, build y audit. El repositorio mobile ejecuta sus tests, typecheck, build y audit. El repositorio padre conserva el workflow de integracion.

## Criterios de aceptacion

- [x] apps/backend/.github/workflows/ci.yml existe y usa Node 22.
- [x] apps/mobile/.github/workflows/ci.yml existe y usa Node 22.
- [x] Cada workflow usa npm ci y permisos de solo lectura.
- [x] Backend ejecuta typecheck, test:ci, build y audit.
- [x] Mobile ejecuta typecheck, test, build y audit.
- [x] Los workflows tienen concurrencia para cancelar ejecuciones obsoletas.
