
import { useState } from "react";

function ManageDoctors() {
  const [name, setName] = useState("");
  const [specialization, setSpecialization] = useState("");
  const [fee, setFee] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(e) {
    e.preventDefault();

    if (!name || !specialization || !fee) {
      setMessage("Please fill in all fields");
    } else if (Number(fee) <= 0 || !Number.isFinite(Number(fee))) {
      setMessage("Enter a valid consultation fee");
    } else {
      setMessage("Doctor details submitted successfully!");

      setName("");
      setSpecialization("");
      setFee("");
    }
  }

  return (
    <div className="page">
      <h2>Admin - Manage Doctors</h2>

      <form onSubmit={handleSubmit}>
        <label>Doctor Name</label>
        <input
          type="text"
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Enter doctor name"
        />

        <label>Specialization</label>
        <input
          type="text"
          value={specialization}
          onChange={(e) => setSpecialization(e.target.value)}
          placeholder="Enter specialization"
        />

        <label>Consultation Fee</label>
        <input
          type="number"
          value={fee}
          onChange={(e) => setFee(e.target.value)}
          placeholder="Enter consultation fee"
        />

        <button type="submit">Add Doctor</button>
      </form>

      {message && <p>{message}</p>}
    </div>
  );
}

export default ManageDoctors;
