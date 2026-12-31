# 🤖 Bot asistente de Instagram

Bot de **Lucas Vidal** para su cuenta profesional de Instagram, usando la **API oficial de Meta**.

## Qué hace

- Revisa tus estadísticas: seguidores y cantidad de publicaciones.
- Publica contenido propio que dejás programado en `cola.json`.
- Puede correr solo desde GitHub Actions, sin tu celular.

## Qué no hace, y por qué

No da likes automáticos, no sigue cuentas, no comenta ni comparte publicaciones ajenas. La API oficial de Instagram no permite esas acciones, y hacerlas con bots no oficiales puede hacer que Instagram suspenda tu cuenta. Este bot trabaja solo con tu contenido y por la vía oficial.

## Cómo configurarlo

1. Tu cuenta de Instagram tiene que ser profesional y estar vinculada a una página de Facebook.
2. Creá una app en [Meta for Developers](https://developers.facebook.com/) y agregá el producto Instagram.
3. Generá un token de acceso de larga duración con permisos de publicación.
4. En GitHub, andá a tu repositorio → **Configuración → Secretos y variables → Acciones** y creá dos secretos:
   - `INSTAGRAM_ACCESS_TOKEN`: tu token. Nunca lo pegues en el código ni lo compartas.
   - `INSTAGRAM_USER_ID`: el ID numérico de tu cuenta profesional.
5. Editá `cola.json` con la URL pública de tu imagen y el texto.
6. Corré el bot desde la pestaña **Acciones** de GitHub, o dejá que corra programado.

## Archivos

- `bot.py`: el programa del bot, en Python.
- `cola.json`: la lista de publicaciones programadas.
