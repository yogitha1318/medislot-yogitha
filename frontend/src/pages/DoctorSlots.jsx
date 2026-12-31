
import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { getDoctorSlots, bookAppointment } from "../services/api";

function DoctorSlots() {

  const { doctorId } = useParams();
  const { token } = useAuth();

  const [date, setDate] = useState("");
  const [slots, setSlots] = useState([]);
  const [slot, setSlot] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  useEffect(() => {
  async function fetchSlots() {
    try {
      setLoading(true);
      setError("");
      setSlots([]);
      setSlot("");

      const data = await getDoctorSlots(doctorId, date, token);

      setSlots(data);
    } catch (err) {
      setError(err.message || "Failed to load time slots");
    } finally {
      setLoading(false);
    }
  }

  if (doctorId && date && token) {
    fetchSlots();
  } else {
    setSlots([]);
    setLoading(false);
  }
}, [doctorId, date, token]);

  async function handleSubmit(e) {
    e.preventDefault();

    if (!date || !slot) {
      setMessage("Please select a date and time slot");
      return;
    }

    try {
     setLoading(true);
     setError("");
     setMessage("");

      const response = await bookAppointment(
        { slot_id: Number(slot) },
        token
      );

     setMessage("Appointment booked successfully!");

     setSlot("");

    // Refresh available slots
      const updatedSlots = await getDoctorSlots(doctorId, date, token);
      setSlots(updatedSlots);

    } catch (err) {
      setError(err.message || "Failed to book appointment");
    } finally {
      setLoading(false);
    }
  }

  return (
  <div className="page">
    <h2>Doctor Slots & Booking</h2>

    <label>Select Appointment Date</label>
    <input
      type="date"
      value={date}
      min={new Date().toISOString().split("T")[0]}
      onChange={(e) => setDate(e.target.value)}
    />

    {loading && <p>Loading available slots...</p>}

    {error && <p className="error-message">{error}</p>}

    <form onSubmit={handleSubmit}>

      <label>Select Time Slot</label>

      {!loading && !error && date && slots.length === 0 && (
        <p>No available slots for this date.</p>
      )}

      {slots.map((availableSlot) => (
        <div key={availableSlot.id}>
          <label>
           <input
             type="radio"
             name="slot"
             value={availableSlot.id}
              checked={slot === String(availableSlot.id)}
              onChange={(e) => setSlot(e.target.value)}
           />

           {availableSlot.start_time} - {availableSlot.end_time}
         </label>
       </div>
      ))}

      <button type="submit">Book Appointment</button>
    </form>

    {message && <p>{message}</p>}
  </div>
);
}

export default DoctorSlots;
