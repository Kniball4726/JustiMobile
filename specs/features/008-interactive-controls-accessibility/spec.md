# Especificacion: Controles interactivos accesibles

## Contexto

La PWA usa controles HTML nativos con Tailwind y componentes compartidos. La revision Syncfusion confirmo que no existe una dependencia Syncfusion ni una necesidad de migrarla.

## Resultado esperado

Todos los controles principales tienen objetivo tactil adecuado, foco visible, nombre accesible y estado deshabilitado semantico. Checkboxes, radios y switches usan controles nativos y estilos consistentes.

## Alcance

- Navegacion desktop/mobile y drawer.
- Botones con icono.
- Campos checkbox/radio.
- Estados disabled.
- Tema claro/oscuro y foco.

## Exclusiones

- Instalacion de Syncfusion.
- Cambios de reglas de negocio o API.

## Criterios de aceptacion

- [x] Controles con icono relevantes tienen aria-label o texto visible.
- [x] Objetivos tactiles principales alcanzan al menos 44 px en dispositivos coarse.
- [x] Los disabled funcionales usan atributo disabled real.
- [x] Focus visible agregado sin remover el indicador nativo.
- [x] Checkbox/radio tienen area de accion clara mediante labels con altura tactil.
- [x] Tests, typecheck y build pasan.
