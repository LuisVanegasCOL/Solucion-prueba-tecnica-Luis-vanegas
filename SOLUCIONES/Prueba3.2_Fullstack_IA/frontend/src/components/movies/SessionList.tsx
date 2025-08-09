import { Link } from "react-router-dom";

interface SessionListProps {
  sessions: any[];
}

// Lista de sesiones con sus horarios y precio
const SessionList = ({ sessions }: SessionListProps) => {
  if (!sessions?.length) return <p className="text-muted-foreground">No hay funciones disponibles para esta fecha.</p>;

  return (
    <div className="grid gap-3 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4">
      {sessions.map((s) => (
        <div key={s.id} className="border rounded-md p-4 bg-card">
          <div className="flex items-center justify-between">
            <span className="font-medium text-sm">Sala {s.cinema_hall}</span>
            <span className="text-xs text-muted-foreground">{s.date}</span>
          </div>
          <div className="mt-2 flex items-center justify-between">
            <span className="text-xl font-bold tracking-tight">{s.time}</span>
            <span className="text-sm">${s.price}</span>
          </div>
          <p className="text-xs text-muted-foreground mt-1">Asientos disp.: {s.available_seats}</p>
          <Link
            to={`/session/${s.id}/seats`}
            className="mt-3 inline-flex w-full items-center justify-center px-3 py-2 rounded-md bg-primary text-primary-foreground hover:opacity-90 transition"
            aria-label={`Elegir asientos para la función de las ${s.time}`}
          >
            Elegir asientos
          </Link>
        </div>
      ))}
    </div>
  );
};

export default SessionList;
