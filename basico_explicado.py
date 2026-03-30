# Importaciones necesarias para el funcionamiento del programa
# Módulo para interactuar con el sistema operativo, usado para acceder a variables de entorno
import os  
# Función para cargar variables de entorno desde un archivo .env
from dotenv import load_dotenv  
# Cliente para interactuar con la API de Groq
from groq import Groq  

# Función principal que maneja la interacción con el modelo de lenguaje
def interactuar_con_llm():
    """
    Programa que se conecta al modelo llama-3.3-70b-versatile, 
    envía un prompt y muestra la respuesta.
    """
    
    # Conectar con el LLM.
    # 1.-) Para conectarse al LLM, se debe usar la clave de API proporcionada por Groq.
    # Cargar las variables de entorno desde el archivo .env
    load_dotenv()
    # Obtener la clave de API de Groq desde las variables de entorno
    api_key = os.environ.get("GROQ_API_KEY")
    # Verificar si la clave de API está disponible; si no, mostrar error y salir
    if not api_key:
        print("Error: No se encontró la variable de entorno GROQ_API_KEY.")
        return

    # 2.-) Iniciar el cliente de Groq con la clave de API.
    # Crear una instancia del cliente de Groq usando la clave de API obtenida
    cliente = Groq(api_key=api_key)

    # Mostrar mensaje de confirmación de conexión al modelo
    print("=== Conectado a llama-3.3-70b-versatile ===")
    
    # 3.-) El usuario ingresa un mensaje (prompt).
    # Solicitar al usuario que ingrese su mensaje o prompt
    prompt_usuario = input("\nIngresa tu mensaje (prompt): ")

    try:
        # Mostrar mensaje indicando que se está procesando la solicitud
        print("\nProcesando...")
        
        # 4.-) El programa envía el prompt al LLM.
        # 5.-) El modelo de lenguaje a emplear será llama-3.3-70b-versatile.
        # Enviar la solicitud de completado al modelo especificado con el mensaje del usuario
        respuesta_llm = cliente.chat.completions.create(
            messages=[
                {
                    # Rol del mensaje: usuario
                    "role": "user",
                    # Contenido del mensaje: el prompt ingresado por el usuario
                    "content": prompt_usuario,
                }
            ],
            # Modelo de lenguaje a usar
            model="llama-3.3-70b-versatile",
        )

        # 6.-) El LLM procesa el mensaje y genera una respuesta.
        # Extraer el contenido de la respuesta generada por el modelo
        contenido_respuesta = respuesta_llm.choices[0].message.content

        # 7.-) El programa recibe la respuesta y la muestra al usuario.
        # Mostrar la respuesta del modelo al usuario
        print("\n--- Respuesta del Modelo ---")
        print(contenido_respuesta)
        print("----------------------------\n")

    # 8.-) El programa maneja posibles errores de conexión o procesamiento.
    # Capturar cualquier excepción que ocurra durante la comunicación con el LLM
    except Exception as e:
        # Mostrar el error al usuario
        print(f"\nOcurrió un error al comunicarse con el LLM: {e}")

# 9.-) El programa se ejecuta en un entorno local, y el usuario puede interactuar con el LLM a través de la terminal.
# Verificar si el script se está ejecutando directamente (no importado como módulo)
if __name__ == "__main__":
    
    # Ejecutar la función principal para interactuar con el LLM.
    # Llamar a la función que maneja la interacción con el modelo de lenguaje
    interactuar_con_llm()