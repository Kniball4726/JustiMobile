# Ejecución: Indicador de entorno de datos

## Estado

Validada localmente. La configuración de servicios Render y secretos de Atlas queda pendiente de ejecución por el operador en sus consolas.

## Cambios realizados

- Backend: expone `dataEnvironment` como `sandbox`, `production` o `unknown` sin incluir URI ni nombre de base.
- Mobile: consulta health y muestra el badge de solo lectura únicamente a MASTER, diferenciando entorno desconocido, no configurado y no verificado.
- `.env.example` documenta la variable no secreta `DATA_ENVIRONMENT`.
- README y esta documentación describen el despliegue actual en Render, no AWS.

## Validación

Comandos ejecutados el 2026-12-13:

- `npm --prefix apps\backend run test:ci` — 14 suites y 152 tests aprobados.
- `npm --prefix apps\backend run typecheck` — aprobado.
- `npm --prefix apps\backend run build` — aprobado.
- `npm --prefix apps\mobile test` — 12 tests aprobados.
- `npm --prefix apps\mobile run typecheck` — aprobado.
- `npm --prefix apps\mobile run build` — aprobado.

## Riesgos y pendientes

- `DATA_ENVIRONMENT` es una etiqueta declarada, no verifica que `MONGODB_URI` apunte al clúster esperado.
- No se modificaron servicios Render ni clústeres/secrets de Atlas desde este repositorio.
