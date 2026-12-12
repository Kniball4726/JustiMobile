# Ejecucion: Reparacion del checkout CI

## Estado

Implementacion aplicada y validada localmente.

## Cambios realizados

- Añadido `.gitmodules` con repositorios backend y mobile.
- `actions/checkout@v4` inicializa submodulos en ambos jobs.
- Verificados los gitlinks y la existencia de sus commits en los remotos.

## Validacion

- YAML de CI parseado correctamente.
- `git submodule status` reconoce ambos submodulos.
- `npm ci`, typecheck, tests, build y audit del backend pasan.
- `npm ci`, typecheck, tests, build y audit del mobile pasan.
- No se pudo ejecutar GitHub Actions remotamente desde esta sesion porque `gh` no esta autenticado; la falla de checkout quedó reproducida y corregida.
- Los cambios de los submodulos deben confirmarse en sus repositorios y actualizarse sus gitlinks en el repositorio padre antes del siguiente push.
