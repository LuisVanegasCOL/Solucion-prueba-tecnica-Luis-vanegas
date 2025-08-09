// src/services/api.ts
// Servicio de API: funciones para interactuar con el backend del cine
// Nota: Mantener el código simple, modular y con manejo de errores básico.
// Comentarios en español para claridad.

const BASE_URL = (import.meta.env.VITE_API_BASE_URL as string) || "http://localhost:8001/api/cinema";

// Helper para manejo de respuestas y errores
async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const text = await res.text().catch(() => "");
    throw new Error(text || `Error de red (${res.status})`);
  }
  return res.json() as Promise<T>;
}

export async function getMovies() {
  // GET {BASE}/movies/
  try {
    const res = await fetch(`${BASE_URL}/movies/`);
    return await handleResponse<{ movies: any[]; count: number }>(res);
  } catch (e) {
    throw new Error(`No se pudo cargar la lista de películas. ${(e as Error).message}`);
  }
}

export async function getMovieDetail(id: string) {
  // GET {BASE}/movies/{id}/
  try {
    const res = await fetch(`${BASE_URL}/movies/${id}/`);
    return await handleResponse<any>(res);
  } catch (e) {
    throw new Error(`No se pudo cargar el detalle de la película. ${(e as Error).message}`);
  }
}

export async function getMovieSessions(movieId: string, date?: string) {
  // GET {BASE}/movies/{id}/sessions/?date=YYYY-MM-DD
  try {
    const url = new URL(`${BASE_URL}/movies/${movieId}/sessions/`);
    if (date) url.searchParams.set("date", date);
    const res = await fetch(url.toString());
    return await handleResponse<{ sessions: any[]; dates_available: string[] }>(res);
  } catch (e) {
    throw new Error(`No se pudieron cargar las funciones. ${(e as Error).message}`);
  }
}

export async function getSessionSeats(sessionId: string) {
  // GET {BASE}/sessions/{id}/seats/
  try {
    const res = await fetch(`${BASE_URL}/sessions/${sessionId}/seats/`);
    return await handleResponse<any>(res);
  } catch (e) {
    throw new Error(`No se pudieron cargar los asientos. ${(e as Error).message}`);
  }
}

export interface PurchasePayload {
  session_id: string;
  seat_id: string;
  customer_name: string;
  customer_email: string;
}

export async function purchaseTicket(payload: PurchasePayload) {
  // POST {BASE}/tickets/purchase/
  try {
    const res = await fetch(`${BASE_URL}/tickets/purchase/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });
    return await handleResponse<{ message: string; ticket: any }>(res);
  } catch (e) {
    throw new Error(`No se pudo completar la compra. ${(e as Error).message}`);
  }
}

export async function getTicket(reference: string) {
  // GET {BASE}/tickets/{reference}/
  try {
    const res = await fetch(`${BASE_URL}/tickets/${reference}/`);
    return await handleResponse<any>(res);
  } catch (e) {
    throw new Error(`No se pudo obtener la entrada. ${(e as Error).message}`);
  }
}
