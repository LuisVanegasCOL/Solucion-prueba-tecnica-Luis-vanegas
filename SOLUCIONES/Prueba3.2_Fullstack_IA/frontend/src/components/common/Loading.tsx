// Componente de carga con spinner accesible
const Loading = ({ label = "Cargando..." }: { label?: string }) => {
  return (
    <div className="w-full flex items-center justify-center py-10" role="status" aria-live="polite">
      <div className="h-6 w-6 border-2 border-ring border-t-transparent rounded-full animate-spin mr-3" aria-hidden />
      <span>{label}</span>
    </div>
  );
};

export default Loading;
