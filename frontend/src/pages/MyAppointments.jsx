
function MyAppointments() {
  const appointments = [
    {
      id: 1,
      doctor: "Dr. Rahul",
      specialization: "Cardiology",
      date: "30-12-2026",
      time: "10:00 AM",
      status: "Confirmed",
    },
    {
      id: 2,
      doctor: "Dr. Priya",
      specialization: "Dermatology",
      date: "02-01-2027",
      time: "11:00 AM",
      status: "Pending",
    },
  ];

  return (
    <div className="page">
      <h2>My Appointments</h2>

      {appointments.map((appointment) => (
        <div className="doctor-card" key={appointment.id}>
          <h3>{appointment.doctor}</h3>
          <p>Specialization: {appointment.specialization}</p>
          <p>Date: {appointment.date}</p>
          <p>Time: {appointment.time}</p>
          <p>Status: {appointment.status}</p>
        </div>
      ))}
    </div>
  );
}

export default MyAppointments;
