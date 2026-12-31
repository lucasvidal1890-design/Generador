"""Bot asistente de Instagram de Lucas (API oficial de Meta).
Publica contenido propio programado y revisa estadísticas.
No da likes, no sigue cuentas ni comenta automáticamente:
la API oficial no lo permite y hacerlo por vías no oficiales
puede suspender la cuenta.
"""
import json, os, sys, urllib.request, urllib.parse

TOKEN = os.environ.get("INSTAGRAM_ACCESS_TOKEN", "")
IG_ID = os.environ.get("INSTAGRAM_USER_ID", "")
BASE = "https://graph.facebook.com/v21.0"

def pedir(ruta, datos=None):
    url = f"{BASE}/{ruta}"
    if datos is not None:
        datos = urllib.parse.urlencode({**datos, "access_token": TOKEN}).encode()
        req = urllib.request.Request(url, data=datos)
    else:
        sep = "&" if "?" in url else "?"
        req = urllib.request.Request(f"{url}{sep}access_token={TOKEN}")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())

def estadisticas():
    datos = pedir(f"{IG_ID}?fields=username,followers_count,media_count")
    print(f"@{datos['username']}: {datos['followers_count']} seguidores, {datos['media_count']} publicaciones")

def publicar(imagen_url, texto):
    contenedor = pedir(f"{IG_ID}/media", {"image_url": imagen_url, "caption": texto})
    resultado = pedir(f"{IG_ID}/media_publish", {"creation_id": contenedor["id"]})
    print("Publicado:", resultado["id"])

def main():
    if not TOKEN or not IG_ID:
        print("Faltan los secretos INSTAGRAM_ACCESS_TOKEN e INSTAGRAM_USER_ID en GitHub.")
        print("Mirá bot-instagram/README.md para configurarlos.")
        return 1
    estadisticas()
    cola_path = os.path.join(os.path.dirname(__file__), "cola.json")
    with open(cola_path, encoding="utf-8") as f:
        cola = json.load(f)
    pendientes = [p for p in cola if not p.get("publicado")]
    if not pendientes:
        print("No hay publicaciones pendientes en la cola.")
        return 0
    siguiente = pendientes[0]
    publicar(siguiente["imagen_url"], siguiente["texto"])
    siguiente["publicado"] = True
    with open(cola_path, "w", encoding="utf-8") as f:
        json.dump(cola, f, ensure_ascii=False, indent=2)
    return 0

if __name__ == "__main__":
    sys.exit(main())
