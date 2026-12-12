# Ejecucion: Migracion segura de dependencias backend

## Estado

Migracion aplicada y validada.

## Cambios realizados

- NestJS 11.2.12, Fastify 5.12.8, Mongoose 9.13.4, Zod 4.6.7 y nestjs-zod 5.6.0.
- Swagger actualizado a 11.4.8 y Jest a 30.5.2.
- Reemplazado `patchNestJsSwagger` por `cleanupOpenApiDoc`.
- Adaptado el filtro de excepciones a la API tipada de nestjs-zod.
- Adaptadas las expiraciones JWT a los tipos de @nestjs/jwt.
- Test CI usa el modo VM de Jest para cargar módulos ESM de Fastify.

## Validacion

| Comando | Resultado |
|---|---|
| `npm --prefix apps/backend ci` | Aprobado |
| `npm --prefix apps/backend run typecheck` | Aprobado |
| `npm --prefix apps/backend run test:ci` | Aprobado: 13 suites, 148 tests |
| `npm --prefix apps/backend run build` | Aprobado |
| `npm --prefix apps/backend audit --omit=dev --audit-level=high` | Aprobado |

## Riesgos pendientes

- El audit completo de desarrollo conserva vulnerabilidades de herramientas de build/test que requieren cambios mayores adicionales.
- El warning de scripts bloqueados de `@parcel/watcher` y `@scarf/scarf` no afecta el gate de produccion ni las pruebas ejecutadas.
- El repositorio padre debe actualizar los gitlinks de apps/backend después de confirmar el submodulo; sin ese paso, GitHub Actions seguirá usando el commit anterior del submodulo.
