# Especificacion: Migracion segura de dependencias backend

## Contexto

El audit de produccion del backend reporta 18 vulnerabilidades: 4 criticas, 10 altas y 4 moderadas. Las correcciones requieren migraciones mayores de NestJS 11, Fastify 5, Mongoose 9, MongoDB driver 7 y Zod 4.

## Resultado esperado

El backend usa versiones compatibles y seguras, conserva contratos HTTP, tenancy, transacciones, autenticacion, validacion y pruebas.

## Alcance

- package.json y package-lock.json de apps/backend.
- Adaptaciones de TypeScript y APIs incompatibles.
- Tests y validacion global.

## Exclusiones

- Cambios funcionales no relacionados.
- Cambios de contratos API.
- Migracion de MongoDB Atlas o datos.

## Criterios de aceptacion

- [x] npm audit --omit=dev --audit-level=high pasa.
- [x] Backend typecheck pasa.
- [x] 13 suites y 148 tests pasan.
- [x] Backend build pasa.
- [x] No cambian contratos HTTP ni reglas de negocio.
- [x] La feature contiene spec, plan y execution.
