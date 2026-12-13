# Ejecucion: CI independiente para backend y mobile

## Estado

Implementacion aplicada y validada localmente.

## Cambios realizados

- Creado `apps/backend/.github/workflows/ci.yml`.
- Creado `apps/mobile/.github/workflows/ci.yml`.
- Ambos workflows usan Node 22, npm ci, permisos de lectura y concurrencia.
- Backend valida typecheck, tests, build y audit de produccion.
- Mobile valida typecheck, tests, build y audit de produccion.

## Validacion

| Repositorio | Resultado |
|---|---|
| Backend typecheck | Aprobado |
| Backend tests | Aprobado: 13 suites, 148 tests |
| Backend build | Aprobado |
| Backend audit | Aprobado |
| Mobile typecheck | Aprobado |
| Mobile tests | Aprobado: 7 tests |
| Mobile build | Aprobado |
| Mobile audit | Aprobado: 0 vulnerabilidades |
| YAML de ambos workflows | Aprobado |

## Pendiente externo

- Confirmar y enviar los cambios en los repositorios backend y mobile.
- Actualizar el gitlink de ambos submodulos en el repositorio padre.
- GitHub Actions se activara una vez que los workflows existan en cada repositorio remoto.
