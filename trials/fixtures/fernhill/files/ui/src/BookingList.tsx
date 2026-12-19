import { useEffect, useState } from "react";

type Booking = {
  id: number;
  room_id: number;
  member_email: string;
  starts_at: string;
  ends_at: string;
  status: string;
  price_cents: number;
};

export function BookingList() {
  const [bookings, setBookings] = useState<Booking[]>([]);

  const load = () =>
    fetch("/api/bookings")
      .then((r) => r.json())
      .then(setBookings)
      .catch(() => setBookings([]));

  useEffect(() => {
    load();
  }, []);

  const cancel = (id: number) =>
    fetch(`/api/bookings/${id}/cancel`, { method: "POST" }).then(load);

  if (bookings.length === 0) return <p>No bookings yet.</p>;

  return (
    <table>
      <tbody>
        {bookings.map((b) => (
          <tr key={b.id} style={{ color: b.status === "cancelled" ? "#999" : "#111" }}>
            <td>{new Date(b.starts_at).toLocaleString()}</td>
            <td>{b.member_email}</td>
            <td>{b.status === "confirmed" ? "Confirmed" : "Cancelled"}</td>
            <td>
              {b.status === "confirmed" && (
                <button onClick={() => cancel(b.id)} style={{ background: "#c0392b", color: "white" }}>
                  🗑
                </button>
              )}
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
