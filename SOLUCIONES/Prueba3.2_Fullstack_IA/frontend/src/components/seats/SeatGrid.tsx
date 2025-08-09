import React from "react";

interface Seat {
  id: string;
  row: string;
  number: number;
  seat_display: string;
  is_available: boolean;
  is_occupied: boolean;
}

interface SeatGridProps {
  seats: Seat[];
  selectedSeatId?: string | null;
  onSelect: (seat: Seat) => void;
}

// Grilla de asientos por filas (A, B, C...)
const SeatGrid: React.FC<SeatGridProps> = ({ seats, selectedSeatId, onSelect }) => {
  // Agrupar asientos por fila
  const byRow = seats.reduce<Record<string, Seat[]>>((acc, s) => {
    if (!acc[s.row]) acc[s.row] = [];
    acc[s.row].push(s);
    return acc;
  }, {});

  // Ordenar asientos por número dentro de cada fila
  Object.keys(byRow).forEach((row) => byRow[row].sort((a, b) => a.number - b.number));

  const rows = Object.keys(byRow).sort();

  return (
    <div className="space-y-4">
      {rows.map((row) => (
        <div key={row} className="flex items-center gap-3">
          <div className="w-6 text-xs text-muted-foreground">{row}</div>
          <div className="grid gap-2" style={{ gridTemplateColumns: `repeat(${byRow[row].length}, minmax(0, 1fr))` }}>
            {byRow[row].map((s) => {
              const isSelected = selectedSeatId === s.id;
              const isUnavailable = !s.is_available && !s.is_occupied;
              const base = "px-3 py-2 rounded-md text-xs border text-foreground";
              const classes = s.is_occupied
                ? "bg-destructive border-destructive cursor-not-allowed opacity-60"
                : isUnavailable
                ? "bg-muted border-muted cursor-not-allowed opacity-60"
                : isSelected
                ? "bg-warning border-warning"
                : "bg-success border-success hover:opacity-90";

              return (
                <button
                  key={s.id}
                  aria-label={`Asiento ${s.seat_display}`}
                  className={`${base} ${classes}`}
                  disabled={s.is_occupied || isUnavailable}
                  onClick={() => onSelect(s)}
                >
                  {s.seat_display}
                </button>
              );
            })}
          </div>
        </div>
      ))}
    </div>
  );
};

export default SeatGrid;
