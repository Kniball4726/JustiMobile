# Plan: Migracion segura de dependencias backend

## Estrategia

Actualizar primero el conjunto compatible de NestJS 12 y Fastify 5. Luego actualizar Mongoose 9, Zod 4 y adaptadores. Ejecutar typecheck y tests tras cada bloque.

## Dependencias objetivo

- @nestjs/common/core/platform-fastify/jwt/passport/mongoose/swagger/testing/config: versiones 11.2 compatibles.
- @nestjs/cli/schematics: 11.
- fastify 5.12.9.
- @fastify/static 10.1.10.
- @fastify/compress 9.4.2.
- @fastify/helmet 13.2.1.
- mongoose 9.13.4.
- zod 4.6.7.
- nestjs-zod 5.6.0.

## Riesgos

- Cambios de tipos de Mongoose.
- Cambios de validacion Zod.
- APIs internas de NestJS.
- Compatibilidad de Swagger.

## Validacion

- npm --prefix apps/backend run typecheck
- npm --prefix apps/backend run test:ci
- npm --prefix apps/backend run build
- npm --prefix apps/backend audit --omit=dev --audit-level=high
