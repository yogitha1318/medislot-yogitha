
import { useState } from "react";
import { Link } from "react-router-dom" ;

function FindDoctor() {
  const [specialization, setSpecialization] = useState("");
  const [doctorName, setDoctorName] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(e) {
    e.preventDefault();

    if (!specialization && !doctorName) {
      setMessage("Enter a doctor name or specialization");
    } else {
      setMessage("Search submitted successfully!");
    }
  }

  return (
    <div className="page">
      <h2>Find a Doctor</h2>

      <form onSubmit={handleSubmit}>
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

      {message && <p>{message}</p>}

      <h3>Available Doctors</h3>

      <div className="doctor-card">
        <h3>Dr. Rahul</h3>
        <p>Specialization: Cardiology</p>
        <p>Consultation Fee: ₹500</p>
        {/* <a href="/doctors/1/slots">View Slots</a> */}
        <Link to="/doctors/1/slots">View Slots</Link>
      </div>

      <div className="doctor-card">
        <h3>Dr. Priya</h3>
        <p>Specialization: Dermatology</p>
        <p>Consultation Fee: ₹600</p>
        {/* <a href="/doctors/2/slots">View Slots</a> */}
        <Link to="/doctors/2/slots">View Slots</Link>
      </div>
    </div>
  );
}

export default FindDoctor;
