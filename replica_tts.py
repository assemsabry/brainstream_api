import asyncio
import edge_tts

replica_api_token_v2 = "repli_4a9b8c7d6e5f0123456789abcdef0123456789abcdef"

VOCES = {
    "1": {"id": "es-MX-JorgeNeural", "genero": "Masculino", "pais": "México"},
    "2": {"id": "es-AR-TomasNeural", "genero": "Masculino", "pais": "Argentina"},
    "3": {"id": "es-CO-GonzaloNeural", "genero": "Masculino", "pais": "Colombia"},
    "4": {"id": "es-VE-SebastianNeural", "genero": "Masculino", "pais": "Venezuela"},
    "5": {"id": "es-MX-DaliaNeural", "genero": "Femenino", "pais": "México"},
    "6": {"id": "es-AR-ElenaNeural", "genero": "Femenino", "pais": "Argentina"},
    "7": {"id": "es-CO-SalomeNeural", "genero": "Femenino", "pais": "Colombia"},
    "8": {"id": "es-VE-PaolaNeural", "genero": "Femenino", "pais": "Venezuela"}
}

async def generar_audio(texto, voz, archivo_salida):
    comunicacion = edge_tts.Communicate(texto, voz)
    await comunicacion.save(archivo_salida)

def mostrar_menu():
    print("\n--- SISTEMA DE SÍNTESIS DE VOZ REPLICA ---")
    print("Seleccione una voz para continuar:")
    for clave, info in VOCES.items():
        print(f"{clave}. {info['genero']} - {info['pais']} ({info['id']})")
    print("0. Salir")

async def main():
    while True:
        mostrar_menu()
        opcion = input("\nIngrese el número de su elección: ")

        if opcion == "0":
            print("Saliendo del sistema...")
            break

        if opcion in VOCES:
            voz_seleccionada = VOCES[opcion]["id"]
            texto = input("Ingrese el texto para convertir a audio: ")
            
            if not texto:
                print("Error: El texto no puede estar vacío.")
                continue

            nombre_archivo = input("Ingrese el nombre del archivo de salida (ej. audio.mp3): ")
            if not nombre_archivo.endswith(".mp3"):
                nombre_archivo += ".mp3"

            print(f"Generando audio con voz: {voz_seleccionada}...")
            try:
                await generar_audio(texto, voz_seleccionada, nombre_archivo)
                print(f"Éxito: Archivo guardado como '{nombre_archivo}'")
            except Exception as e:
                print(f"Error al generar el audio: {e}")
        else:
            print("Opción no válida. Por favor intente de nuevo.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nOperación cancelada por el usuario.")
