# Importaciones necesarias para el funcionamiento del programa
import os  # Módulo para interactuar con el sistema operativo, usado para acceder a variables de entorno
from dotenv import load_dotenv  # Función para cargar variables de entorno desde un archivo .env
from groq import Groq  # Cliente para interactuar con la API de Groq

def interactuar_con_llm():
    """
    Programa que se conecta al modelo llama-3.3-70b-versatile, 
    envía un prompt y muestra la respuesta, con funcionalidades adicionales.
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
    
    # Inicializar la lista de mensajes con el contexto del sistema para restringir respuestas a programación
    # El mensaje de sistema define el rol del asistente, limitando respuestas solo a temas de programación
    messages = [
        {
            "role": "system",
            "content": "Eres un asistente especializado en programación. Solo responde preguntas relacionadas con programación. Si la pregunta no es sobre programación, responde que no puedes ayudar con eso.",
        }
    ]
    
    # Ciclo de conversación: continúa hasta que el usuario escriba "salir"
    # Este bucle permite una conversación continua, manteniendo el historial para contexto
    while True:
        # 3.-) El usuario ingresa un mensaje (prompt).
        # Validar que el mensaje no esté vacío
        # Bucle interno para asegurar que el input no sea vacío antes de procesar
        while True:
            prompt_usuario = input("\nIngresa tu mensaje (prompt) o 'salir' para terminar: ").strip()
            if prompt_usuario:
                break
            else:
                print("El mensaje no puede estar vacío. Inténtalo de nuevo.")
        
        # Verificar si el usuario quiere salir
        # Comparar en minúsculas para permitir variaciones como "SALIR" o "Salir"
        if prompt_usuario.lower() == "salir":
            print("Conversación terminada. ¡Hasta luego!")
            break
        
        # Agregar el mensaje del usuario a la lista de mensajes
        # Esto mantiene el historial de la conversación para respuestas coherentes
        messages.append({"role": "user", "content": prompt_usuario})

        try:
            # Mostrar mensaje indicando que se está procesando la solicitud
            print("\nProcesando...")
            
            # 4.-) El programa envía el prompt al LLM.
            # 5.-) El modelo de lenguaje a emplear será llama-3.3-70b-versatile.
            # Enviar la solicitud de completado al modelo especificado con el historial de mensajes
            respuesta_llm = cliente.chat.completions.create(
                messages=messages,
                model="llama-3.3-70b-versatile",
            )

            # 6.-) El LLM procesa el mensaje y genera una respuesta.
            # Extraer el contenido de la respuesta generada por el modelo
            contenido_respuesta = respuesta_llm.choices[0].message.content

            # Agregar la respuesta del asistente a la lista de mensajes para mantener el contexto
            # Esto permite que futuras respuestas consideren el historial completo
            messages.append({"role": "assistant", "content": contenido_respuesta})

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
            # En caso de error, continuar el ciclo para permitir reintentar

# 9.-) El programa se ejecuta en un entorno local, y el usuario puede interactuar con el LLM a través de la terminal.
# Verificar si el script se está ejecutando directamente (no importado como módulo)
if __name__ == "__main__":
    
    # Ejecutar la función principal para interactuar con el LLM.
    # Llamar a la función que maneja la interacción con el modelo de lenguaje
    interactuar_con_llm()