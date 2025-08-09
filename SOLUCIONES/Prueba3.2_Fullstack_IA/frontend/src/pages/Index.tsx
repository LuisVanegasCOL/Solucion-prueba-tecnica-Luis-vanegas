import { useEffect, useMemo, useState } from "react";
import { getMovies } from "@/services/api";
import Loading from "@/components/common/Loading";
import ErrorAlert from "@/components/common/ErrorAlert";
import MovieCard from "@/components/movies/MovieCard";
import SEO from "@/components/common/SEO";

const Index = () => {
  const [data, setData] = useState<{ movies: any[]; count: number } | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const refresh = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await getMovies();
      setData(res);
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    refresh();
  }, []);

  const jsonLd = useMemo(() => {
    const items = (data?.movies || []).map((m, i) => ({
      "@type": "ListItem",
      position: i + 1,
      url: `/movie/${m.id}`,
      name: m.title,
    }));
    return {
      "@context": "https://schema.org",
      "@type": "ItemList",
      itemListElement: items,
    };
  }, [data]);

  return (
    <div className="container py-8">
      <SEO title="Cartelera de Cine | CineX" description="Películas en cartelera, horarios y entradas." canonical="/" jsonLd={jsonLd} />
      <section className="mb-8">
        <div className="rounded-xl border bg-gradient-to-r from-primary/10 to-accent/20 p-8">
          <h1 className="text-3xl font-bold">Cartelera</h1>
          <p className="text-muted-foreground">Explora las películas disponibles y reserva tus asientos.</p>
          <button onClick={refresh} className="mt-4 px-4 py-2 rounded-md border hover:bg-accent">
            Actualizar
          </button>
        </div>
      </section>

      {loading && <Loading />}
      {error && <ErrorAlert message={error} />}

      {!loading && !error && (
        <section aria-label="Lista de películas" className="grid gap-6 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4">
          {(data?.movies || []).map((m) => (
            <MovieCard key={m.id} movie={m} />
          ))}
        </section>
      )}
    </div>
  );
};

export default Index;
