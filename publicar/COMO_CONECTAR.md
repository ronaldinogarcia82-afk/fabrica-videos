# Cómo conectar tus cuentas (se hace UNA sola vez)

Estas autorizaciones solo las puedes dar tú, porque son tus cuentas. Después de esto, la fábrica publica sola.
Las claves se guardan en `~/.config/fabrica/`, nunca dentro del proyecto, y nunca se pegan en el chat.

## Google AI Studio (voz "Sulafat") — necesario para la voz
Tu clave gratis de https://aistudio.google.com/apikey ya está guardada en el entorno de Claude, pero se manda
como `Authorization: Bearer`, y Google la rechaza (error 401). Corrígelo así:
1. En la app de Claude, abre el menú del entorno en la barra de título de la sesión → **Editar**.
2. En **Network secrets** (o "API credentials"), edita el de `generativelanguage.googleapis.com`:
   encabezado (header) **`x-goog-api-key`**, **sin** prefijo "Bearer", y el valor = tu clave.
3. Abre una sesión nueva (o espera un minuto) y prueba: `python3 motor/voz.py "Hola" prueba.wav`
En tu propia computadora basta con `export GEMINI_API_KEY=tu_clave`.

## TikTok
Desde el chat con Claude: "conecta mi TikTok". Usa la herramienta `tiktok_connect` y te abre la autorización.

## YouTube (canal)
1. Entra a https://console.cloud.google.com → crea un proyecto → "APIs y servicios" → habilita **YouTube Data API v3**.
2. "Pantalla de consentimiento OAuth": tipo Externo, agrégate como usuario de prueba.
   (Mientras la app esté en "prueba", el permiso vence cada 7 días: publícala para que no venza.)
3. "Credenciales" → "Crear ID de cliente OAuth" → tipo **App de escritorio**. Guarda el client_id y el client_secret.
4. Saca el refresh_token con https://developers.google.com/oauthplayground
   (engranaje → "Use your own OAuth credentials" → alcance `https://www.googleapis.com/auth/youtube.upload`
   → Authorize → "Exchange authorization code for tokens").
5. Crea `~/.config/fabrica/youtube.json`:
   `{"client_id": "...", "client_secret": "...", "refresh_token": "..."}`

## Facebook (página)
1. Necesitas una **página** de Facebook (los Reels se publican en una página, no en el perfil personal).
2. https://developers.facebook.com → Crear app (tipo "Empresa") → agrega el producto "Facebook Login para empresas".
3. En el "Explorador de la API Graph" pide los permisos `pages_show_list`, `pages_read_engagement`,
   `pages_manage_posts`, genera un token de usuario y cámbialo por uno de **larga duración**.
4. Llama a `GET /me/accounts` con ese token: te da el `id` de la página y su `access_token`
   (el token de página sacado de uno de larga duración no vence).
5. Crea `~/.config/fabrica/facebook.json`: `{"page_id": "...", "page_token": "..."}`

## Monetización (requisitos aproximados; revisa las reglas vigentes de cada plataforma)
- **YouTube:** Programa de Socios (YPP); para Shorts se pide un mínimo de suscriptores y de vistas de Shorts.
- **Facebook:** Monetización de contenido de Meta, solo con invitación o en los países donde esté habilitada.
- **TikTok:** Programa de Creadores (videos de más de 1 minuto para cobrar), con requisitos de seguidores y vistas.
- En todas: contenido original. Nada de reuploads ni música con derechos de autor.
