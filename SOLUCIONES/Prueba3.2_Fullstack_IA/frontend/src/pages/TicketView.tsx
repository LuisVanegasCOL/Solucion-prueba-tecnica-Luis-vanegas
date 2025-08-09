import { useEffect, useMemo, useState } from "react";
import { useParams } from "react-router-dom";
import { getTicket } from "@/services/api";
import Loading from "@/components/common/Loading";
import ErrorAlert from "@/components/common/ErrorAlert";
import SEO from "@/components/common/SEO";

const TicketView = () => {
  const { reference } = useParams();
  const [data, setData] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!reference) return;
    setLoading(true);
    setError(null);
    (async () => {
      try {
        const res = await getTicket(reference);
        setData(res);
      } catch (e) {
        setError((e as Error).message);
      } finally {
        setLoading(false);
      }
    })();
  }, [reference]);

  const jsonLd = useMemo(() => data ? {
    "@context": "https://schema.org",
    "@type": "Ticket",
    ticketToken: data.booking_reference,
    totalPrice: data.total_price,
    ticketedSeat: data.seat?.seat_display,
  } : undefined, [data]);

  if (loading) return <Loading />;
  if (error) return <ErrorAlert message={error} />;
  if (!data) return null;

  return (
    <div className="container py-8">
      <SEO
        title={`Entrada ${data.booking_reference} | CineX`}
        description={`Consulta de entrada para ${data.session?.date} ${data.session?.time}`}
        canonical={`/ticket/${data.booking_reference}`}
        jsonLd={jsonLd}
      />

      <div className="flex justify-center">
        <div
          className="w-[360px] rounded-md border bg-white text-black shadow-sm p-5"
          style={{ fontFamily: "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace" }}
        >
          <div className="text-center">
            <div className="text-sm tracking-widest">CineX</div>
            <div className="text-xs">RECIBO DE CAJA - TPV</div>
            <div className="text-[11px] mt-1 text-gray-600">Ref: {data.booking_reference}</div>
          </div>

          <div className="border-t border-dashed my-3" />

          <div className="text-[13px] space-y-1">
            <div className="flex justify-between"><span>Película</span><span className="text-right max-w-[58%] truncate">{data.session?.movie_title || data.movie}</span></div>
            <div className="flex justify-between"><span>Sala</span><span>{data.session?.cinema_hall_name}</span></div>
            <div className="flex justify-between"><span>Fecha</span><span>{data.session?.date}</span></div>
            <div className="flex justify-between"><span>Hora</span><span>{data.session?.time}</span></div>
            <div className="flex justify-between"><span>Asiento</span><span>{data.seat?.seat_display}</span></div>
            <div className="flex justify-between"><span>Cliente</span><span className="max-w-[58%] truncate text-right">{data.customer_name}</span></div>
            <div className="flex justify-between"><span>Estado</span><span>{data.status}</span></div>
          </div>

          <div className="border-t border-dashed my-3" />

          <div className="text-[13px] space-y-1">
            <div className="flex justify-between"><span>Subtotal</span><span>${Number(data.total_price).toFixed(2)}</span></div>
            <div className="flex justify-between"><span>IVA</span><span>$0.00</span></div>
            <div className="flex justify-between font-bold text-[14px]"><span>Total</span><span>${Number(data.total_price).toFixed(2)}</span></div>
          </div>

          <div className="border-t border-dashed my-3" />

          <div
            className="h-12 w-full"
            style={{ background: "repeating-linear-gradient(90deg,#000 0,#000 2px,#fff 2px,#fff 4px)" }}
          />
          <div className="text-center text-[11px] tracking-[0.3em] mt-1">{data.booking_reference}</div>

          <div className="mt-4 flex items-center justify-between">
            <button
              type="button"
              onClick={() => window.print()}
              className="px-3 py-2 rounded-md border text-[12px] hover:bg-gray-50"
            >
              Imprimir
            </button>
            <a href="/" className="px-3 py-2 rounded-md bg-black text-white text-[12px] hover:opacity-90">Inicio</a>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TicketView;
