# Especificación: Constitución SDD del repositorio

## Contexto

JustiMobile está migrando a Spec-Driven Development. El repositorio ya cuenta con reglas generales en `AGENTS.md`, pero carece de una norma constitucional que haga obligatorio documentar cada cambio mediante especificación, plan y ejecución.

## Actor

- Desarrolladores y agentes que implementen cambios en el repositorio.
- Revisores que evalúen trazabilidad, modularidad y evidencia.

## Resultado esperado

Cada cambio debe producir artefactos SDD versionados antes y después de la implementación, y el código afectado debe ser revisado para mantener modularidad y evitar crecimiento monolítico.

## Requisitos funcionales

1. El repositorio debe contar con `specs/templates/constitution.md` como fuente normativa.
2. Cada cambio debe crear `spec.md`, `plan.md` y `execution.md` bajo `specs/features/<id>-<slug>/`.
3. La especificación debe incluir contexto, actores, requisitos, casos límite y criterios medibles.
4. El plan debe incluir alcance, archivos, riesgos, compatibilidad, pruebas y estrategia de modularidad.
5. La ejecución debe registrar cambios, comandos, resultados, refactorizaciones y riesgos pendientes.
6. Antes de finalizar, el código afectado debe ser revisado y refactorizado cuando sea necesario.
7. `README.md` debe actualizarse cuando el cambio afecte uso, configuración, arquitectura, despliegue o capacidades visibles.
8. `AGENTS.md` y `MEMORY.md` deben referenciar la constitución y el flujo obligatorio.

## Requisitos no funcionales

- Documentación en español.
- Estructura predecible y versionada.
- Reglas comprobables sin depender de decisiones implícitas.
- Compatibilidad con los flujos actuales de backend, mobile y agente experimental.
- No introducir secretos, certificados, dependencias ni artefactos locales.

## Casos límite

- Cambio documental sin impacto en el producto: requiere SDD, pero puede omitir actualización del README.
- Cambio transversal: debe definir contratos backend/frontend.
- Cambio con validación no ejecutable: debe documentarse el motivo y el riesgo.
- Cambio que revele una contradicción constitucional: detener la implementación y solicitar decisión.

## Criterios de aceptación

- [ ] `specs/templates/constitution.md` contiene los principios obligatorios y el ciclo SDD.
- [ ] La constitución exige los tres artefactos por cambio.
- [ ] La constitución exige refactorización modular antes de finalizar.
- [ ] La constitución define cuándo actualizar el README.
- [ ] `AGENTS.md` enlaza la constitución y reproduce el flujo obligatorio.
- [ ] `MEMORY.md` refleja la estructura `specs/features`.
- [ ] Esta feature contiene `spec.md`, `plan.md` y `execution.md`.
- [ ] La documentación no contiene secretos ni referencias a artefactos locales.
