# Importamos la librería requests para hacer peticiones HTTP
import requests

def get_api_data(url: str):
    """
    Función para obtener datos de una API y devolverlos como lista de tuplas.
    :param url: URL de la API
    :return: Lista de tuplas (clave, valor)
    """
    try:
        # Hacemos la petición a la API
        respuesta = requests.get(url)

        # Validamos que la respuesta fue exitosa (código 200)
        respuesta.raise_for_status()

        # Convertimos el resultado a formato JSON (dict de Python)
        datos = respuesta.json()

        # Convertimos el diccionario en una lista de tuplas
        # .items() devuelve pares clave-valor
        lista_tuplas = list(datos.items())

        return lista_tuplas

    except requests.exceptions.RequestException as e:
        print(f"Error en la petición: {e}")
        return []
    except ValueError:
        print("Error al convertir la respuesta a JSON")
        return []

# Ejemplo de uso:
if __name__ == "__main__":
    url1 = "https://invelonjobinterview.herokuapp.com/api/test1"
    url2 = "https://invelonjobinterview.herokuapp.com/api/test2"

    print(get_api_data(url1))
    print(get_api_data(url2))
