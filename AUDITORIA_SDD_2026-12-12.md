# Auditoria SDD — 2026-12-12

## 1. Sumario ejecutivo

- Estado general: el harness SDD tiene una fuente central clara y artefactos de feature completos.
- Se inventariaron 28 elementos principales: 10 skills, 3 workflows/documentos de automatizacion, scripts, memoria y directorios de specs/evidencias visibles.
- Se encontraron 3 puntos principales de atencion: memoria tecnica desactualizada, referencia de skill multitenant apuntando a otra motor y metadatos de instalacion con rutas que no coinciden con la ubicacion actual.
- Duplicacion evidente no pudo confirmarse en los 28 elementos; varias skills son opcionales por tarea.
- Revision segura: no se modificaron archivos existentes ni se ejecutaron cambios de Git.

## 2. El SDD principal

- El flujo oficial se declara en [AGENTS.md](./AGENTS.md) y prevalece la [constitucion SDD](./specs/templates/constitution.md).
- El ciclo obligatorio es especificacion, plan, implementacion/refactorizacion, verificacion y ejecucion documentada.
- Los cambios funcionales deben crear `spec.md`, `plan.md` y `execution.md` bajo `specs/features/<id>-<slug>/`.
- El README se actualiza si cambia configuracion, capacidades, arquitectura, despliegue o flujo operativo.
- No existe `CLAUDE.md`, ni `.claude/`, ni `.codex/config.toml`; bajo esta auditoria esto no se clasifica como lacuna porque la constitucion actual usa `AGENTS.md`.
- No se encontro una configuracion de motor propia ni un indice de harness separado. Las fuentes reales son AGENTS.md, constitucion y specs/features.

## 3. Tabla de achados

| Item | Rótulo(s) | Evidencia | Recomendación |
|---|---|---|---|
| [MEMORY.md](./MEMORY.md) | OBSOLETO, CONFLITANTE | Lineas 10 y 52 registran 6 tests mobile y Vite 5; el estado verificable actual usa 7 tests, Vite 8 y la feature 006 ejecuto 148 tests backend. Las lineas 147-148 dicen que CI no valida seguridad/dependencias, pero [.github/workflows/ci.yml](./.github/workflows/ci.yml:34) y lineas 54 incluyen audit de dependencias. | ESCLARECER |
| [.agents/skills/multitenant/SKILL.md](./.agents/skills/multitenant/SKILL.md:67) | CONFLITANTE | La linea 67 apunta a `@.claude/skills/multitenant/REFERENCE.md`, pero el recurso existe en [.agents/skills/multitenant/REFERENCE.md](./.agents/skills/multitenant/REFERENCE.md). La referencia `.claude/skills/multitenant/REFERENCE.md` no existe en el repositorio. | ESCLARECER |
| [skills-lock.json](./skills-lock.json) | AMBIGUO | Las entradas registran rutas como `skills/...` y `.claude/skills/...`, mientras el repositorio conserva las skills instaladas bajo `.agents/skills/...`. No puede determinarse si el archivo representa una fuente de instalacion historica o una ruta activa sin revisar su consumidor. | ESCLARECER |

## 4. Recomendaciones

- Actualizar MEMORY.md despues de cada feature relevante o cambiar su contenido a un resumen estable que remita a execution.md. La memoria actual contradice el stack, la cantidad de tests y las capacidades actuales de CI.
- Resolver la referencia multitenant para que la skill apunte al recurso real bajo `.agents/skills/multitenant/REFERENCE.md`, si ese motor es el consumidor efectivo.
- Clarificar si skills-lock.json es metadato de origen/instalacion o manifiesto activo. Mientras no exista un consumidor verificable, no conviene asumir que sus rutas estan rotas ni modificarlo automaticamente.

## 5. Dúvidas para el dono do repo

- Las skills opcionales `.agents/skills/syncfusion-react-buttons/`, `.agents/skills/syncfusion-react-cards/` y varias skills de UI no tienen evidencias de referencia de entrada o ejecucion dentro del repositorio, pero pueden activarse por solicitud puntual del usuario. No se clasificaron como NO UTILIZADO.
- La skill `sdd-auditoria-harness` no tiene referencias de entrada dentro del harness ni archivos de reporte anteriores, pero fue invocada directamente en esta ejecucion y su uso es deliberadamente puntual. No se clasificó como NO UTILIZADO.
- La ausencia de `CLAUDE.md`, `.claude/` y `.codex/` no puede considerarse una lacuna para este repositorio, pero hay que confirmar si otro motor fuera de estos archivos consume el AGENTS.md.
- No se pudo comprobar recencia Git para muchos archivos `.agents/` porque estan sin seguimiento o el historial no registra la ruta. Se evito inventar fechas.
- No se confirmo si skills-lock.json participa automaticamente en el arranque del motor o solo registra instalaciones externas.

## 6. O que está BOM

- AGENTS.md y la constitucion declaran un ciclo SDD, precedencia, criterios de calidad y alcance del repositorio.
- Las features 001-006 conservan spec, plan y execution, lo que crea trazabilidad y evita cambios sin evidencia.
- El workflow CI tiene permisos de solo lectura, concurrencia y auditoria de dependencias de produccion.
- Los servicios sensibles mantienen modularidad por dominio y separan contexto, servicios, helpers y pruebas.
- El directorio `.agents/skills/` contiene referencias locales y metadatos suficientes para auditar sin depender de la red.

---

Nenhuma alteração foi feita — a faxina em si é decisão humana.
