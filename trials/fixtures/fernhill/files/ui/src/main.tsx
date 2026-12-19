import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BookingList } from "./BookingList";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <h1>Fernhill bookings</h1>
    <BookingList />
  </StrictMode>,
);
