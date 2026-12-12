# Especificacion: CI, CD seguro y hardening de despliegue

## Contexto y problema

El proyecto dispone de CI para backend y PWA, pero no aplica todos los controles operativos: carece de permisos explicitos, concurrencia, lint centralizado, auditoria de dependencias y despliegue controlado. La configuracion de Render habilita provision y seed automaticos en produccion, lo que puede modificar datos al iniciar el servicio.

Ademas, el reporte de auditoria del PWA identifica vulnerabilidades de desarrollo en esbuild y Vite. La version instalada de Vite exige una migracion separada y comprobable.

## Actores

- Desarrolladores que crean pull requests.
- Build cop o mantenedor que aprueba merges y releases.
- Operador de Render que administra produccion.
- Usuarios finales de backend y PWA.

## Resultado esperado

Los cambios llegan a main solo si pasan controles reproducibles. El despliegue a Render queda separado del CI, usa un secret externo y requiere accion manual. Los seeds no se ejecutan automaticamente en produccion. Vite queda actualizado y probado si la migracion es compatible.

## Requisitos funcionales

1. CI debe ejecutarse en pushes y pull requests a main, master y develop.
2. CI debe declarar permisos de solo lectura y cancelar ejecuciones obsoletas del mismo grupo.
3. Backend y mobile deben conservar typecheck, tests y build en jobs independientes.
4. CI debe auditar dependencias de produccion y rechazar vulnerabilidades high o critical.
5. Render debe usar seed automatico en false en produccion.
6. CD debe activar solo mediante workflow_dispatch o aprobacion de entorno GitHub.
7. El deploy a Render debe usar un secret GitHub llamado RENDER_DEPLOY_HOOK_PRODUCTION.
8. El CD no debe incluir URLs secretas, hooks ni credenciales en el repositorio.
9. La dependencia Vite debe actualizarse junto con su plugin React y lockfile.
10. README debe documentar CI/CD, despliegue manual y variables de seed.

## Requisitos no funcionales

- Ningun workflow debe imprimir secretos.
- La logica de CI/CD debe permanecer declarativa y modular.
- No se modifica backend, API, tenancy, autorizacion ni persistencia salvo configuracion de seed.
- Los cambios deben conservar Node 22.
- El deploy debe ser reversible desde Render y no eliminar recursos.

## Restricciones y compatibilidad

- Render puede ya tener Auto Deploy activo. El nuevo CD sera manual para evitar despliegues duplicados hasta confirmar la configuracion del dashboard.
- La existencia de staging no puede verificarse desde el repositorio.
- Las cuentas de prueba y credenciales son externas y no se incorporaran al repositorio.
- No se crean secretos con valores reales.

## Casos limite

- Secret de deploy ausente: el workflow falla con mensaje seguro.
- Vulnerabilidad baja/moderada: no bloquea el gate high/critical si --omit=dev.
- CI ejecutado sobre docs solamente: no requiere un despliegue.
- Reintento de deploy: Render puede devolver conflicto o crear una revision duplicada; se registra el resultado.
- Seed habilitado accidentalmente: render.yaml y ejemplos deben expresar false por defecto.

## Criterios de aceptacion

- [x] ci.yml incluye permissions y concurrency.
- [x] CI incluye auditoria de dependencias de produccion.
- [x] Render tiene DB_AUTO_SEED=false.
- [x] Existe un workflow CD manual para Render sin secretos versionados.
- [ ] El workflow CD usa GitHub Environment production configurado con aprobacion.
- [x] Vite y plugin React quedan actualizados y pasan typecheck, test y build.
- [x] README explica operaciones de CI/CD.
- [x] Los tres artefactos SDD existen y execution.md registra resultados reales.
- [x] No hay cambios a contratos ni comportamiento funcional.

