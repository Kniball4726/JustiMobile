# Especificacion: Reparacion del checkout CI

## Contexto

GitHub Actions falla antes de ejecutar pruebas porque apps/backend y apps/mobile son gitlinks, pero el repositorio no declara `.gitmodules`. El checkout intenta recorrer submodulos sin URL y termina con `fatal: No url found for submodule path`.

## Resultado esperado

CI obtiene el repositorio principal y ambos submodulos con commits registrados, permitiendo ejecutar typecheck, tests, build y audit.

## Criterios de aceptacion

- [x] Existe `.gitmodules` con backend y mobile.
- [x] El workflow inicializa submodulos.
- [x] Los gitlinks apuntan a commits existentes.
- [x] CI no falla durante checkout según la estructura y commits remotos verificados.
- [x] Tests, typecheck, build y audit aplicables pasan localmente.
