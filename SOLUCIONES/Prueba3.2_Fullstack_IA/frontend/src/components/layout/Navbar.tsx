import { FormEvent, useState } from "react";
import { useNavigate } from "react-router-dom";

// Navbar simple con búsqueda de referencia de ticket
// Comentarios en español para claridad
const Navbar = () => {
  const [ref, setRef] = useState("");
  const navigate = useNavigate();

  const onSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (ref.trim()) {
      navigate(`/ticket/${encodeURIComponent(ref.trim())}`);
      setRef("");
    }
  };

  return (
    <nav className="border-b bg-card/60 backdrop-blur supports-[backdrop-filter]:bg-card/60">
      <div className="container flex items-center justify-between py-4">
        <a href="/" className="font-bold text-lg">CineX</a>
        <div className="flex items-center gap-4">
          <a href="/" className="hover:underline">Inicio</a>
          <form onSubmit={onSubmit} className="flex items-center gap-2">
            <input
              aria-label="Buscar entrada por referencia"
              placeholder="Referencia"
              value={ref}
              onChange={(e) => setRef(e.target.value)}
              className="px-3 py-2 rounded-md border bg-background"
            />
            <button
              type="submit"
              className="px-3 py-2 rounded-md bg-primary text-primary-foreground hover:opacity-90 transition"
              aria-label="Ver entrada"
            >
              Ver entrada
            </button>
          </form>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
