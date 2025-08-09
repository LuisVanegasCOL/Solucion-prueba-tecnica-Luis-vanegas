import { useEffect, useMemo, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { getSessionSeats, purchaseTicket } from "@/services/api";
import Loading from "@/components/common/Loading";
import ErrorAlert from "@/components/common/ErrorAlert";
import SeatLegend from "@/components/seats/SeatLegend";
import SeatGrid from "@/components/seats/SeatGrid";
import PurchaseForm from "@/components/seats/PurchaseForm";
import { toast } from "@/hooks/use-toast";
import SEO from "@/components/common/SEO";

const SeatSelection = () => {
  const { sessionId } = useParams();
  const navigate = useNavigate();

  const [data, setData] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selectedSeat, setSelectedSeat] = useState<any | null>(null);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    if (!sessionId) return;
    setLoading(true);
    setError(null);
    (async () => {
      try {
        const res = await getSessionSeats(sessionId);
        setData(res);
      } catch (e) {
        setError((e as Error).message);
      } finally {
        setLoading(false);
      }
    })();
  }, [sessionId]);

  const total = useMemo(() => {
    if (!data) return 0;
    return selectedSeat ? Number(data.price) : 0;
  }, [data, selectedSeat]);

  const onPurchase = async (name: string, email: string) => {
    if (!sessionId || !selectedSeat?.id) return;
    setSubmitting(true);
    try {
      const res = await purchaseTicket({
        session_id: sessionId,
        seat_id: selectedSeat.id,
        customer_name: name,
        customer_email: email,
      });
      toast({ title: "Compra exitosa", description: res.message || "Tu entrada ha sido generada." });
      const reference = res.ticket?.booking_reference || res.ticket?.id;
      if (reference) navigate(`/ticket/${encodeURIComponent(reference)}`);
    } catch (e) {
      toast({ title: "Error en la compra", description: (e as Error).message });
      setError((e as Error).message);
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) return <Loading />;
  if (error) return <ErrorAlert message={error} />;
  if (!data) return null;

  return (
    <div className="container py-8">
      <SEO
        title={`Selecciona tu asiento - ${data.movie} | CineX`}
        description={`Elige tu asiento para la función del ${data.date} a las ${data.time}.`}
        canonical={`/session/${data.id}/seats`}
      />
      <div className="grid lg:grid-cols-[1fr,320px] gap-8 items-start">
        <section className="space-y-4">
          <div className="rounded-md border p-4">
            <h1 className="text-xl font-bold">Mapa de asientos</h1>
            <p className="text-sm text-muted-foreground">Sala {data.cinema_hall} • {data.date} • {data.time}</p>
            <div className="mt-6">
              <SeatLegend />
            </div>
            <div className="mt-6">
              <SeatGrid seats={data.seats || []} selectedSeatId={selectedSeat?.id || null} onSelect={setSelectedSeat} />
            </div>
          </div>
        </section>

        <aside className="space-y-4">
          <div className="rounded-md border p-4 bg-card">
            <h2 className="font-semibold">Resumen</h2>
            <p className="text-sm text-muted-foreground">Precio unitario: ${data.price}</p>
            <p className="text-sm">Seleccionado: {selectedSeat ? selectedSeat.seat_display : "Ninguno"}</p>
            <p className="text-lg font-bold mt-2">Total: ${total}</p>
          </div>
          <div className="rounded-md border p-4 bg-card">
            <h3 className="font-semibold mb-2">Datos del comprador</h3>
            <PurchaseForm onSubmit={onPurchase} disabled={!selectedSeat || submitting} />
          </div>
        </aside>
      </div>
    </div>
  );
};

export default SeatSelection;
