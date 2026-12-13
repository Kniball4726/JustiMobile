# Especificación: Indicador de entorno de datos

## Contexto

La aplicación puede apuntar a una base MongoDB de pruebas o a la base de producción mediante `MONGODB_URI`. El usuario detectó que algunas escrituras terminaron en la base de test y necesita distinguir claramente el entorno activo.

## Actor

- Operador que despliega y configura servicios independientes de Render y MongoDB Atlas.
- Usuario MASTER que necesita identificar a qué entorno está conectado antes de operar.

## Resultado esperado

Sandbox y Producción se despliegan como entornos separados. El backend informa un identificador explícito y no sensible del entorno de datos; la PWA muestra una insignia de solo lectura con ese valor. La PWA no puede cambiar la conexión a MongoDB.

## Requisitos funcionales

1. El backend lee `DATA_ENVIRONMENT`; acepta `sandbox` y `production`. Si falta o no es válido, informa `unknown`, sin asumir que es producción.
2. `GET /api/v1/health` incluye `dataEnvironment` y no devuelve `MONGODB_URI`, nombres de base, credenciales u otros secretos.
3. La PWA consulta el endpoint de salud y presenta únicamente al usuario MASTER en la barra superior «Sandbox», «Producción» o un estado explícito de entorno no verificado/no configurado.
4. El indicador es de solo lectura: no cambia `MONGODB_URI`, no cambia el entorno del backend y no escribe en ninguna base.
5. La documentación de despliegue indica cómo mantener servicios backend separados en Render, usar un secreto `MONGODB_URI` distinto por entorno y apuntar cada frontend a la API del mismo entorno.

## Requisitos no funcionales y seguridad

- No exponer secretos ni información interna de la base en el endpoint público de salud.
- No guardar credenciales MongoDB en `VITE_*` ni en el repositorio.
- Mantener compatibilidad con entornos existentes: si no tienen `DATA_ENVIRONMENT`, la interfaz debe decir que no pudo verificarlo.
- Sin cambios de esquema, datos ni dependencias.

## Contrato backend/frontend

Respuesta exitosa de `GET /api/v1/health`:

```json
{
  "status": "ok",
  "service": "justimobile-pos-crm-api",
  "dataEnvironment": "sandbox",
  "database": {
    "connected": true,
    "pingMs": 1
  },
  "serverTimestamp": "ISO-8601"
}
```

`dataEnvironment` es `sandbox`, `production` o `unknown`. No representa una orden para conmutar la base.

## Casos límite

- Falta `DATA_ENVIRONMENT` o su valor no pertenece al conjunto permitido: el backend informa `unknown`.
- API inaccesible o health check no exitoso: la PWA muestra «Entorno no verificado», no una etiqueta por defecto.
- Backend anterior sin `dataEnvironment`: la PWA muestra «Entorno no configurado».
- MongoDB no está disponible: el indicador no afirma que la conexión a producción esté lista.

## Criterios de aceptación

- [ ] El backend devuelve `sandbox` y `production` según `DATA_ENVIRONMENT`.
- [ ] Valor ausente/inválido produce `unknown`.
- [ ] El contrato no incluye URI, usuario, password ni nombre de base.
- [ ] La PWA muestra estados de Sandbox, Producción, desconocido y no verificado.
- [ ] No existe acción de UI que cambie el entorno o la base activa.
- [ ] README explica la separación de servicios y secretos en Render, sin exponerlos al frontend.
- [ ] Tests backend/frontend focalizados, typecheck y builds pertinentes pasan.
- [ ] No se modifican esquemas, datos ni lockfiles.

## Supuestos

- El backend actual se despliega en Render; la etiqueta es independiente del proveedor y de `NODE_ENV`.
- La separación de servicios y datos se configura fuera de la aplicación; el cambio real de entorno requiere publicar el servicio correspondiente.
- `DATA_ENVIRONMENT` debe configurarse junto con el `MONGODB_URI` correcto del servicio por el operador. La etiqueta no inspecciona ni revela el nombre real de la base.
