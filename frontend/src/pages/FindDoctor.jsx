
import { useState, useEffect, useMemo } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { getDoctors } from "../services/api";

function FindDoctor() {

  const { token } = useAuth();

  const [doctors, setDoctors] = useState([]);
  const [doctorName, setDoctorName] = useState("");
  const [specialization, setSpecialization] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [debouncedDoctorName, setDebouncedDoctorName] = useState("");
  // const [message, setMessage] = useState("");

  useEffect(() => {
    async function fetchDoctors() {
      try {
        setLoading(true);
        setError("");

        const data = await getDoctors({}, token);

       setDoctors(data);
     } catch (err) {
       setError(err.message || "Failed to load doctors");
     } finally {
       setLoading(false);
     }
    }

   if (token) {
     fetchDoctors();
   }
  }, [token]);

  useEffect(() => {
    const timer = setTimeout(() => {
      setDebouncedDoctorName(doctorName);
    }, 300);

    return () => clearTimeout(timer);
  }, [doctorName]);

  const filteredDoctors = useMemo(() => {
   return doctors.filter((doctor) => {
     const matchesName = doctor.user.name
       .toLowerCase()
       .includes(debouncedDoctorName.toLowerCase());

      const matchesSpecialization = specialization
        ? doctor.specialization.toLowerCase() === specialization.toLowerCase()
        : true;

      return matchesName && matchesSpecialization;
    });
  }, [doctors, debouncedDoctorName, specialization]);



  // function handleSubmit(e) {
  //   e.preventDefault();

  //   if (!specialization && !doctorName) {
  //     setMessage("Enter a doctor name or specialization");
  //   } else {
  //     setMessage("Search submitted successfully!");
  //   }
  // }

  return (
    <div className="page">
      <h2>Find a Doctor</h2>

      <form >
        <label>Doctor Name</label>
        <input
          type="text"
          value={doctorName}
          onChange={(e) => setDoctorName(e.target.value)}
          placeholder="Enter doctor name"
        />

        <label>Specialization</label>
        <select
          value={specialization}
          onChange={(e) => setSpecialization(e.target.value)}
        >
          <option value="">Select specialization</option>
          <option value="Cardiology">Cardiology</option>
          <option value="Dermatology">Dermatology</option>
          <option value="Neurology">Neurology</option>
          <option value="Pediatrics">Pediatrics</option>
        </select>

        <button type="submit">Search Doctors</button>
      </form>

      {/* {message && <p>{message}</p>} */}

      <h3>Available Doctors</h3>

      {loading && <p>Loading doctors...</p>}

      {error && <p className="error-message">{error}</p>}

      {!loading && !error && filteredDoctors.length === 0 && (
        <p>No doctors found.</p>
      )}

      {filteredDoctors.map((doctor) => (
        <div className="doctor-card" key={doctor.id}>
          <h3>{doctor.user.name}</h3>
          <p>Specialization: {doctor.specialization}</p>
          <p>Consultation Fee: ₹{doctor.consultation_fee}</p>

          <Link to={`/doctors/${doctor.id}/slots`}>
            View Slots
          </Link>
        </div>
      ))}
    </div>
  );
}

export default FindDoctor;
