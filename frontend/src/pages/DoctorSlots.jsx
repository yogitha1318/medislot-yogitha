
import { useState } from "react";

function DoctorSlots() {
  const [date, setDate] = useState("");
  const [slot, setSlot] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(e) {
    e.preventDefault();

    if (!date || !slot) {
      setMessage("Please select a date and time slot");
    } else {
      setMessage("Appointment booking submitted successfully!");
    }
  }

  return (
    <div className="page">
      <h2>Doctor Slots & Booking</h2>

      <h3>Dr. Rahul</h3>
      <p>Specialization: Cardiology</p>

      <form onSubmit={handleSubmit}>
        <label>Select Appointment Date</label>
        <input
          type="date"
          value={date}
          onChange={(e) => setDate(e.target.value)}
        />

        <label>Select Time Slot</label>
        <select
          value={slot}
          onChange={(e) => setSlot(e.target.value)}
        >
          <option value="">Select a slot</option>
          <option value="10:00 AM">10:00 AM</option>
          <option value="11:00 AM">11:00 AM</option>
          <option value="02:00 PM">02:00 PM</option>
          <option value="04:00 PM">04:00 PM</option>
        </select>

        <button type="submit">Book Appointment</button>
      </form>

      {message && <p>{message}</p>}
    </div>
  );
}

export default DoctorSlots;
