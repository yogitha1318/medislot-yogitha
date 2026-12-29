
import { useState } from "react";

function DoctorSchedule() {
  const [date, setDate] = useState("");

  const appointments = [
    {
      id: 1,
      patient: "John",
      time: "10:00 AM",
      status: "Booked",
    },
    {
      id: 2,
      patient: "Sarah",
      time: "11:00 AM",
      status: "Booked",
    },
    {
      id: 3,
      patient: "Available",
      time: "12:00 PM",
      status: "Available",
    },
  ];

  return (
    <div className="page">
      <h2>Doctor Daily Schedule</h2>

      <label>Select Date</label>
      <input
        type="date"
        value={date}
        onChange={(e) => setDate(e.target.value)}
      />

      <h3>Daily Appointments</h3>

      {appointments.map((appointment) => (
        <div className="doctor-card" key={appointment.id}>
          <p>Patient: {appointment.patient}</p>
          <p>Time: {appointment.time}</p>
          <p>Status: {appointment.status}</p>
        </div>
      ))}
    </div>
  );
}

export default DoctorSchedule;
