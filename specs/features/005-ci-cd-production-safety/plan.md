# Plan: CI, CD seguro y hardening de despliegue

## Estrategia

Aplicar primero los controles de CI y produccion. Luego migrar Vite en un cambio acotado dentro de la misma feature y validar build. Finalmente agregar CD manual de Render sin desplegar automaticamente ni asumir proveedores adicionales.

## Alcance incluido

- .github/workflows/ci.yml.
- Nuevo workflow .github/workflows/deploy-render.yml.
- render.yaml.
- apps/backend/.env.example.
- apps/mobile/package.json y package-lock.json.
- README.md.
- Dependabot opcional para alertas semanales.

## Alcance excluido

- Credenciales reales, hooks o claves.
- Cambios de API, tenancy, autenticacion, ventas o base de datos.
- Configuracion de staging que no pueda resolverse desde el repositorio.
- Desactivacion de Auto Deploy existente sin acceso al dashboard de Render.
- Pruebas visuales autenticadas que requieran cuentas externas.

## Archivos previstos

| Archivo | Cambio |
|---|---|
| .github/workflows/ci.yml | permisos, concurrencia y auditoria |
| .github/workflows/deploy-render.yml | CD manual de Render |
| .github/dependabot.yml | actualizaciones npm semanales |
| render.yaml | seed automatico deshabilitado |
| apps/backend/.env.example | documentar seed deshabilitado por defecto |
| apps/mobile/package.json | actualizar Vite y plugin React |
| apps/mobile/package-lock.json | lockfile reproducible |
| README.md | documentar CI/CD y secrets operativos |

## Implementacion

1. Crear la especificacion y plan.
2. Endurecer CI sin cambiar los jobs funcionales existentes.
3. Cambiar DB_AUTO_SEED a false en Render.
4. Agregar deploy manual mediante deploy hook almacenado como secret.
5. Agregar Dependabot para npm sin configurar credenciales.
6. Actualizar Vite y plugin React con npm; ejecutar las pruebas small, full y build.
7. Actualizar README con despliegue manual y variables.
8. Refactorizar workflow YAML solo si aparecen duplicaciones o errores.
9. Ejecutar validacion local y documentar limites externos.

## CD

El workflow manual usa RENDER_DEPLOY_HOOK_PRODUCTION en GitHub Environment production. Si el secret no existe, falla antes de solicitar el despliegue. No imprime el valor ni la URL completa.

El environment de GitHub puede configurarse para exigir aprobaciones. La aprobacion no se puede crear mediante este repositorio.

## Migracion Vite

Antes de actualizar se verificaran los scripts y plugin React. Dependencias de actualizacion:

- vite: 8.4.2.
- @vitejs/plugin-react: 6.3.1.

Validacion obligatoria:

- npm --prefix apps/mobile run typecheck.
- npm --prefix apps/mobile test.
- npm --prefix apps/mobile run build.

Si falla, revertir solo esas cuatro modificaciones de dependencia y documentar incompatibilidad.

## Riesgos y mitigaciones

- **CD duplicado con Auto Deploy:** workflow manual y sin trigger push.
- **Hook expuesto:** secret GitHub y log sin echo.
- **Deploy a ambiente incorrecto:** input y environment production.
- **Seed accidental:** false en render.yaml y ejemplo del backend.
- **Vulnerabilidad no resuelta:** mantener gate npm audit; no actualizar manualmente a versiones desconocidas.
- **Dependencia incompatible:** lockfile y rollback a dependencias anteriores.

## Reversion

- Restaurar ci.yml o deploy-render.yml por archivo.
- Restaurar DB_AUTO_SEED=true solo temporalmente si el dashboard confirma necesidad de bootstrap; debe ser una decision documentada.
- Revertir cambios de Vite y lockfile si la build falla.

