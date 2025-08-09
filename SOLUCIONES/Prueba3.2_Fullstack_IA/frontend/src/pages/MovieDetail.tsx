import { useEffect, useMemo, useState } from "react";
import { useParams } from "react-router-dom";
import { getMovieDetail, getMovieSessions } from "@/services/api";
import Loading from "@/components/common/Loading";
import ErrorAlert from "@/components/common/ErrorAlert";
import SessionList from "@/components/movies/SessionList";
import SEO from "@/components/common/SEO";

const formatDate = (d: Date) => d.toISOString().slice(0, 10);

const MovieDetail = () => {
  const { id } = useParams();
  const [movie, setMovie] = useState<any | null>(null);
  const [sessions, setSessions] = useState<any[]>([]);
  const [datesAvailable, setDatesAvailable] = useState<string[]>([]);
  const [date, setDate] = useState<string>(formatDate(new Date()));
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!id) return;
    setLoading(true);
    setError(null);
    (async () => {
      try {
        const [m, sess] = await Promise.all([
          getMovieDetail(id),
          getMovieSessions(id, date),
        ]);
        setMovie(m);
        setSessions(sess.sessions);
        setDatesAvailable(sess.dates_available || []);
      } catch (e) {
        setError((e as Error).message);
      } finally {
        setLoading(false);
      }
    })();
  }, [id, date]);

  const seoJson = useMemo(() => movie ? {
    "@context": "https://schema.org",
    "@type": "Movie",
    name: movie.title,
    image: movie.poster_url,
    genre: movie.genre,
    aggregateRating: {
      "@type": "AggregateRating",
      ratingValue: movie.rating,
      ratingCount: 1
    }
  } : undefined, [movie]);

  if (loading) return <Loading />;
  if (error) return <ErrorAlert message={error} />;
  if (!movie) return null;

  return (
    <div className="container py-8">
      <SEO
        title={`${movie.title} - Detalles | CineX`}
        description={movie.description?.slice(0, 150) || `Detalles de ${movie.title}`}
        canonical={`/movie/${movie.id}`}
        jsonLd={seoJson}
      />
      <div className="grid md:grid-cols-[240px,1fr] gap-6 items-start">
        <img
          src={movie.poster_url}
          alt={`Póster de ${movie.title}`}
          className="w-full rounded-md border"
        />
        <div className="space-y-2">
          <h1 className="text-2xl font-bold">{movie.title}</h1>
          <p className="text-sm text-muted-foreground">{movie.genre} • {movie.duration_minutes} min • Dir: {movie.director}</p>
          <p className="text-sm">⭐ {movie.rating} • Estreno: {movie.release_date}</p>
          <p className="mt-4 text-base leading-relaxed">{movie.description}</p>

          <section className="mt-6 space-y-3">
            <div className="flex items-center gap-3">
              <label className="text-sm" htmlFor="date">Fecha</label>
              <input
                id="date"
                type="date"
                className="px-3 py-2 rounded-md border bg-background"
                value={date}
                onChange={(e) => setDate(e.target.value)}
                min={datesAvailable[0] || undefined}
                max={datesAvailable[datesAvailable.length - 1] || undefined}
              />
              <button
                type="button"
                onClick={() => setDate(formatDate(new Date()))}
                className="px-3 py-2 rounded-md border hover:bg-accent"
              >
                Hoy
              </button>
            </div>
            <SessionList sessions={sessions} />
          </section>
        </div>
      </div>
    </div>
  );
};

export default MovieDetail;
