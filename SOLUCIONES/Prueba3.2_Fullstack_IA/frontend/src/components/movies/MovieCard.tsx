import { Link } from "react-router-dom";

interface MovieCardProps {
  movie: any;
}

// Tarjeta de película con micro-interacción y accesibilidad
const MovieCard = ({ movie }: MovieCardProps) => {
  return (
    <article className="group rounded-lg overflow-hidden border bg-card hover:shadow-xl transition-transform duration-300 hover:-translate-y-1">
      <div className="aspect-[2/3] overflow-hidden">
        <img
          src={movie.poster_url}
          alt={`Póster de ${movie.title}`}
          loading="lazy"
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
        />
      </div>
      <div className="p-4 space-y-2">
        <h3 className="text-lg font-semibold line-clamp-1">{movie.title}</h3>
        <p className="text-sm text-muted-foreground">
          {movie.duration_minutes} min • {movie.genre} • ⭐ {movie.rating}
        </p>
        <p className="text-xs text-muted-foreground">Funciones: {movie.sessions_count}</p>
        <div className="pt-2">
          <Link
            to={`/movie/${movie.id}`}
            className="inline-flex items-center px-3 py-2 rounded-md bg-primary text-primary-foreground hover:opacity-90 transition"
            aria-label={`Ver funciones de ${movie.title}`}
          >
            Ver funciones
          </Link>
        </div>
      </div>
    </article>
  );
};

export default MovieCard;
