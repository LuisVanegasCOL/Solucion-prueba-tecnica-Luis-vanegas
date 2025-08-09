import threading


def concurrency_with_coffee() -> None:
    """
    Muestra: "- I'm tired, Bob! Do you know that our bodies are made of coffee?  -Try drinking it! - You're right!"
    - Inicializa e inicia 5 threads en orden (1..5)
    - Usa eventos para sincronizar el orden de impresión: 2 -> 4 -> 1 -> 5 -> 3
    - Optimizado sin esperas activas ni sleeps
    """
    # Orden de impresión requerido por el enunciado
    order_to_print = [2, 4, 1, 5, 3]

    # Frases por thread (id -> texto). Se mantiene el contenido exacto pedido.
    phrases_by_thread = {
        1: "are made of coffee? ",
        2: "Do you know ",
        3: "it! ",
        4: " that our bodies ",
        5: " -Try drinking ",  # con espacio inicial para reflejar los 2 espacios antes del guion
    }

    # Crear un evento por thread para controlar su turno de impresión
    events_by_thread = {i: threading.Event() for i in range(1, 6)}

    # Mapa para encadenar qué thread habilita al siguiente
    chain_next = {order_to_print[i]: order_to_print[i + 1] for i in range(len(order_to_print) - 1)}

    def worker(thread_id: int) -> None:
        # Esperar a que sea su turno
        events_by_thread[thread_id].wait()
        # Imprimir su fragmento sin salto de línea
        print(phrases_by_thread[thread_id], end="")
        # Desbloquear al siguiente en la cadena, si aplica
        next_id = chain_next.get(thread_id)
        if next_id is not None:
            events_by_thread[next_id].set()

    # Mensaje inicial, sin salto de línea y con espacio final
    print("- I'm tired, Bob! ", end="")

    # Crear threads en el orden 1..5
    threads = []
    for thread_id in [1, 2, 3, 4, 5]:
        t = threading.Thread(target=worker, args=(thread_id,), name=f"T{thread_id}")
        threads.append(t)

    # Iniciar threads en el orden 1..5
    for t in threads:
        t.start()

    # Disparar el primero en el orden de impresión (thread 2)
    events_by_thread[order_to_print[0]].set()

    # Esperar a que todos terminen
    for t in threads:
        t.join()

    # Mensaje final con salto de línea
    print("- You're right!")


if __name__ == "__main__":
    concurrency_with_coffee()
