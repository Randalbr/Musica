import os
import time
from spotdl import Spotdl

def descargar_playlist(url, carpeta_destino="Musica"):
    # Crear carpeta destino
    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)

    # Inicializar Spotdl solo con credenciales
    spotdl = Spotdl(
        client_id="TU_CLIENT_ID",        # 👈 reemplaza
        client_secret="TU_CLIENT_SECRET" # 👈 reemplaza
    )

    print(f"\n🎵 Descargando desde: {url}\n")

    # Buscar canciones/playlist/álbum
    canciones = spotdl.search([url])

    total = len(canciones)
    for i, cancion in enumerate(canciones, 1):
        print(f"⬇️ {i}/{total} → {cancion.display_name}")
        try:
            # spotdl descarga en la carpeta actual
            spotdl.download_songs([cancion])
            # mover el archivo descargado a carpeta_destino
            for archivo in os.listdir():
                if archivo.lower().endswith(".mp3") and cancion.name.lower() in archivo.lower():
                    os.rename(archivo, os.path.join(carpeta_destino, archivo))
        except Exception as e:
            print(f"⚠️ Error descargando {cancion.display_name}: {e}")

        # ⚡ Pausa para evitar rate limit
        time.sleep(2)

    print(f"\n✅ Descarga completada en: {carpeta_destino}\n")


if __name__ == "__main__":
    url = input("👉 Pega la URL de tu playlist/canción/álbum de Spotify: ")
    descargar_playlist(url)

#Para funcionar Tambien desbes decargar ffmpeg https://www.gyan.dev/ffmpeg/builds/