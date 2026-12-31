import { useState, useEffect, useMemo } from "react";
import { useAuth } from "../context/AuthContext";
import { getMyAppointments } from "../services/api";

function MyAppointments() {

  const { token } = useAuth();

  const [appointments, setAppointments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [statusFilter, setStatusFilter] = useState("all");

  const filteredAppointments = useMemo(() => {
    if (statusFilter === "all") {
     return appointments;
   }

   return appointments.filter(
     (appointment) => appointment.status.toLowerCase() === statusFilter
    );
  }, [appointments, statusFilter]);

  useEffect(() => {
    async function fetchAppointments() {
      try {
        setLoading(true);
        setError("");

        const data = await getMyAppointments(token);
        setAppointments(data);
      } catch (err) {
        setError(err.message || "Failed to load appointments");
      } finally {
        setLoading(false);
     }
   }

    if (token) {
      fetchAppointments();
    }
  }, [token]);

  

  return (
  <div className="page">
    <h2>My Appointments</h2>

    <label>Filter by status: </label>

    <select
      value={statusFilter}
      onChange={(e) => setStatusFilter(e.target.value)}
    >
      <option value="all">All</option>
      <option value="booked">Booked</option>
     <option value="cancelled">Cancelled</option>
    </select>

    {loading && <p>Loading appointments...</p>}

    {error && <p className="error">{error}</p>}

    {!loading && !error && appointments.length === 0 && (
      <p>You have no appointments yet.</p>
    )}

    {!loading && !error && appointments.length > 0 && filteredAppointments.length === 0 && (
      <p>No appointments found for this status.</p>
    )}
    
    {!loading && filteredAppointments.map((appointment) => (
      <div className="doctor-card" key={appointment.id}>
        <h3>Appointment #{appointment.id}</h3>

        <p>
          Date: {appointment.slot.slot_date}
        </p>

        <p>
          Time: {appointment.slot.start_time.slice(0, 5)} -{" "}
          {appointment.slot.end_time.slice(0, 5)}
        </p>

        <p>Status: {appointment.status}</p>
      </div>
    ))}
  </div>
);
}
export default MyAppointments;
