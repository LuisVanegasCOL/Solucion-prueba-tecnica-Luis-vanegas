// Leyenda de colores para los asientos
const Item = ({ colorClass, label }: { colorClass: string; label: string }) => (
  <div className="flex items-center gap-2 text-sm">
    <span className={`inline-block h-4 w-4 rounded-sm border ${colorClass}`} aria-hidden />
    <span>{label}</span>
  </div>
);

const SeatLegend = () => {
  return (
    <div className="flex flex-wrap gap-4 p-3 rounded-md border bg-card">
      <Item colorClass="bg-success border-success" label="Disponible" />
      <Item colorClass="bg-destructive border-destructive" label="Ocupado" />
      <Item colorClass="bg-warning border-warning" label="Seleccionado" />
      <Item colorClass="bg-muted border-muted" label="No disponible" />
    </div>
  );
};

export default SeatLegend;
