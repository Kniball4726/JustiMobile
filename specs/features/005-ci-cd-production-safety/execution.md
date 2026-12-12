# Ejecucion: CI, CD seguro y hardening de despliegue

## Estado

Implementacion principal aplicada. CI/CD declarativo, seed seguro y migracion mobile quedaron listos. Quedan configuraciones externas en GitHub/Render y una migracion mayor del backend para resolver las vulnerabilidades criticas detectadas por audit. Se considera cerrada la implementación verificable del repositorio.

## Cambios realizados

- [.github/workflows/ci.yml](../../../.github/workflows/ci.yml): permisos de lectura, concurrencia y auditoria de dependencias de produccion para backend y mobile.
- [.github/workflows/deploy-render.yml](../../../.github/workflows/deploy-render.yml): despliegue manual a produccion mediante secret `RENDER_DEPLOY_HOOK_PRODUCTION`.
- [.github/dependabot.yml](../../../.github/dependabot.yml): actualizaciones semanales de npm para raiz, backend y mobile.
- [render.yaml](../../../render.yaml): `DB_AUTO_SEED=false`.
- [apps/backend/.env.example](../../../apps/backend/.env.example): ejemplo de seed deshabilitado.
- Mobile: Vite 8.4.2 y plugin React 6.3.1; esbuild declarado como dependencia directa del runner de tests.
- [README.md](../../../README.md): documentacion de CI, despliegue manual Render y seed seguro.

## Refactorizacion y modularidad

Los workflows separan CI, CD y actualizacion automatizada de dependencias. No se concentran logica de despliegue ni secretos en el codigo de la aplicacion. La migracion mobile conserva el runner de tests existente y solo declara su dependencia directa.

## Validacion ejecutada

| Comando | Resultado |
|---|---|
| `npm --prefix apps/mobile run typecheck` | Aprobado |
| `npm --prefix apps/mobile test` | Aprobado: 7 tests |
| `npm --prefix apps/mobile run build` | Aprobado con Vite 8.4.2 |
| `npm --prefix apps/mobile audit --omit=dev --audit-level=high` | Aprobado: 0 vulnerabilidades |
| `npm --prefix apps/backend run typecheck` | Aprobado |
| `npm --prefix apps/backend run test:ci` | Aprobado: 13 suites, 148 tests |
| `npm --prefix apps/backend run build` | Aprobado |
| Parseo YAML de CI, CD, Dependabot y Render | Aprobado |

## Hallazgos externos y pendientes

- La auditoria backend actual reporta 18 vulnerabilidades de produccion: 4 criticas, 10 altas y 4 moderadas. Requieren migraciones mayores de Fastify/Nest/Mongoose/MongoDB/Zod. `npm audit fix` no fue forzado y no se aplicaron cambios mayores fuera de la especificacion original.
- El paso de auditoria backend en CI deja el workflow sujeto a bloquear el merge hasta completar esa migracion. Esto es intencional: no se omitio ni se transformo en success false.
- No se ejecutó el deploy real. Render no expuso el servicio ni el hook al repositorio; el secret debe crearse en GitHub como `RENDER_DEPLOY_HOOK_PRODUCTION`.
- El environment `production` de GitHub debe existir y puede configurarse con aprobadores.
- No se confirmo desde el repositorio si Render ya tiene Auto Deploy activo. La estrategia implementada usa workflow_dispatch para evitar duplicar despliegues.
- No se incorporaron cuentas de prueba ni secretos. La validacion autenticada por roles queda pendiente.

## Riesgos operativos

- Mantener ambos sistemas de deploy activos puede duplicar releases. Revisar Render antes del primer dispatch.
- El seed de produccion queda deshabilitado. Si existe una base nueva que aun necesita bootstrap, usar el proceso manual controlado, no reactivar el seed en cada reinicio.
- La migracion Vite paso las pruebas actuales, pero no reemplaza la validacion visual de todas las pantallas autenticadas.
