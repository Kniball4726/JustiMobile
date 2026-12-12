# Especificación: sincronización SDD de AGENTS y MEMORY

## Contexto y problema

AGENTS.md define las reglas operativas, pero MEMORY.md no está referenciado desde AGENTS.md y puede quedar desactualizado después de una feature. La memoria actual conserva resultados baselines anteriores y afirma una cobertura de CI que ya no coincide con el estado verificable actual.

## Actor

- Agentes de IA que implementan cambios en JustiMobile.
- Usuarios que mantienen documentación SDD.

## Resultado esperado

AGENTS.md obliga a consultar MEMORY.md al inicio de cualquier cambio y a mantener ambos documentos sincronizados al finalizar una feature. MEMORY.md registra el estado técnico verificable actual sin reemplazar la evidencia detallada de specs/features.

## Requisitos funcionales

1. AGENTS.md debe contener una referencia obligatoria a MEMORY.md.
2. AGENTS.md debe indicar que MEMORY.md se lee antes de implementar.
3. AGENTS.md debe exigir actualizar MEMORY.md cuando una feature cambie arquitectura, stack, pruebas, CI/CD, capacidades o riesgos conocidos.
4. Los cambios documentales menores pueden omitir MEMORY.md si no modifican ninguno de esos puntos.
5. execution.md sigue siendo la evidencia detallada; MEMORY.md mantiene únicamente el resumen vigente.
6. MEMORY.md debe reflejar el estado actual de versiones, pruebas, CI, features ejecutadas y riesgos conocidos.

## Criterios de aceptación

- [x] AGENTS.md referencia MEMORY.md con una sección visible.
- [x] La obligación de actualizar MEMORY.md está incorporada al flujo SDD.
- [x] MEMORY.md no contiene resultados contradictos con los documentos de execution actuales.
- [x] La feature contiene spec.md, plan.md y execution.md.
- [x] No se cambia código ejecutable ni configuración.
