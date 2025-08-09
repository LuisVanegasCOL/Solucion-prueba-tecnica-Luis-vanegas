const Footer = () => {
  return (
    <footer className="border-t">
      <div className="container py-8 text-sm text-muted-foreground flex items-center justify-between">
        <p>© {new Date().getFullYear()} CineX. Todos los derechos reservados.</p>
        <a href="/" className="hover:underline">Volver al inicio</a>
      </div>
    </footer>
  );
};

export default Footer;
