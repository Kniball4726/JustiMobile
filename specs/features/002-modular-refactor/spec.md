# Especificación: Refactorización modular integral

## Contexto

El proyecto mantiene una arquitectura modular en backend y frontend, pero existen vistas, servicios y utilidades extensos que pueden concentrar responsabilidades. También debe verificarse la presencia de código muerto, exports sin consumidores y duplicación de lógica.

La refactorización debe mejorar mantenibilidad sin alterar contratos externos ni comportamiento observable.

## Actor

- Desarrolladores que mantienen backend y frontend.
- Usuarios de POS, CRM, tesorería, administración y master.
- Revisores que deben validar compatibilidad, seguridad y rendimiento.

## Resultado esperado

El backend y frontend quedan organizados por responsabilidades claras, con módulos pequeños y cohesivos, sin código muerto confirmado y sin cambios funcionales involuntarios. La refactorización se ejecuta incrementalmente por dominio para limitar riesgo.

## Requisitos funcionales

1. Auditar backend y frontend para identificar:
   - archivos extensos con múltiples responsabilidades;
   - exports, funciones, tipos y variables sin consumidores;
   - lógica duplicada entre módulos;
   - dependencias internas incorrectas o circulares;
   - componentes, hooks y servicios que puedan extraerse sin cambiar contratos.
2. Refactorizar cada dominio por etapas preservando API, rutas, estados y UX.
3. Eliminar únicamente código muerto cuya ausencia pueda demostrarse con análisis estático y pruebas.
4. Mantener separación de responsabilidades:
   - backend: HTTP, orquestación, dominio, helpers, DTOs y persistencia;
   - frontend: vistas orquestadoras, componentes, hooks, servicios API y utilidades.
5. Añadir pruebas de integración/E2E para proteger los flujos críticos afectados.
6. Mantener compatibilidad con tenancy, autorización, transacciones, idempotencia y cola offline.
7. Actualizar el README si cambian comandos, arquitectura o operación.

## Requisitos no funcionales

- TypeScript estricto.
- Sin cambios de contratos externos salvo especificación separada.
- Sin secretos ni artefactos locales.
- Cambios pequeños, revisables y verificables por dominio.
- No introducir dependencias salvo necesidad demostrada.
- Preservar rendimiento de carga y bundles de la PWA.

## Alcance por fases

1. Auditoría y línea base.
2. Backend: dominios con mayor concentración de responsabilidades.
3. Frontend: vistas y hooks con mayor complejidad.
4. Eliminación de código muerto confirmado.
5. Pruebas de integración/E2E de flujos críticos.
6. Validación global y documentación final.

## Casos límite

- Símbolo aparentemente sin uso pero consumido dinámicamente: conservar hasta confirmar.
- Código de compatibilidad legado: mantener si protege contratos o migraciones.
- Refactorización que cambie un contrato: detenerse y crear una especificación separada.
- Integración externa fallida: preservar estado pendiente/reintentable.
- PWA offline: mantener persistencia, idempotencia y recuperación ante red intermitente.

## Criterios de aceptación

- [x] Existe una auditoría reproducible de archivos grandes y código potencialmente muerto.
- [x] Los dominios refactorizados mantienen contratos y comportamiento.
- [x] No quedan módulos monolíticos identificados dentro del alcance sin justificación documentada.
- [x] El código muerto eliminado tiene evidencia estática y cobertura de pruebas.
- [ ] Las pruebas de integración/E2E críticas pasan contra infraestructura real; queda como pendiente externo.
- [x] `npm test`, `npm run typecheck` y `npm run build` pasan.
- [x] No se introducen secretos, dependencias innecesarias ni artefactos locales.
- [x] El README se actualiza si la arquitectura o operación cambia.
- [x] `execution.md` registra cambios por fase, comandos, resultados y riesgos.
