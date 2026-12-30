
import { useState , useEffect } from "react";
import { useAuth } from "../context/AuthContext";
import { createDoctor , getDoctors, deleteDoctor, updateDoctor } from "../services/api";

import DoctorCard from "../components/DoctorCard";

function ManageDoctors() {

  const { token } = useAuth();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [specialization, setSpecialization] = useState("General");
  const [fee, setFee] = useState("");
  const [message, setMessage] = useState("");

  const [doctors, setDoctors] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isUpdating, setIsUpdating] = useState(false);
  const [deletingDoctorId, setDeletingDoctorId] = useState(null);

  const [currentPage, setCurrentPage] = useState(1);
  const [pageSize] = useState(10);
  const [hasNextPage, setHasNextPage] = useState(false);

  const [editingDoctorId, setEditingDoctorId] = useState(null);
  const [editName, setEditName] = useState("");
  const [editEmail, setEditEmail] = useState("");
  const [editSpecialization, setEditSpecialization] = useState("General");
  const [editFee, setEditFee] = useState("");

  async function fetchDoctors() {
    setLoading(true);
    setError("");

    try {
      const data = await getDoctors(
        {
          page: currentPage,
          size: pageSize,
        },
        token
      );
      setDoctors(data);

      const nextPageData = await getDoctors(
      {
      page: currentPage + 1,
      size: pageSize,
      },
      token
      );

setHasNextPage(nextPageData.length > 0);
    } catch (error) {
      setError(error.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchDoctors();
  }, [currentPage]);

 async function handleDelete(doctorId) {
  const confirmDelete = window.confirm(
    "Are you sure you want to delete this doctor?"
  );

  if (!confirmDelete) {
    return;
  }

  try {
    setDeletingDoctorId(doctorId);
    // await new Promise((resolve) => setTimeout(resolve, 2000));
    await deleteDoctor(doctorId, token);

    setMessage("Doctor deleted successfully!");
    fetchDoctors();
  } catch (error) {
    setError(error.message);
  } finally {
    setDeletingDoctorId(null);
  }
}

  function handleEdit(doctor) {
    setEditingDoctorId(doctor.id);
    setEditName(doctor.user.name);
    setEditEmail(doctor.user.email);
    setEditSpecialization(doctor.specialization);
    setEditFee(doctor.consultation_fee);
  }

  async function handleUpdate(e) {
    e.preventDefault();
    setError("");
    setMessage("");

   if (!editName || !editEmail || !editSpecialization || !editFee) {
     setError("Please fill in all fields");
     return;
   }

   if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(editEmail)) {
     setError("Please enter a valid email");
     return;
    }

    if (Number(editFee) <= 0 || !Number.isFinite(Number(editFee))) {
     setError("Enter a valid consultation fee");
     return;
   }

    try {

      setIsUpdating(true);
      // await new Promise((resolve) => setTimeout(resolve, 2000));

     const doctorData = {
       name: editName,
       email: editEmail,
        specialization: editSpecialization,
       consultation_fee: Number(editFee),
     };

      await updateDoctor(editingDoctorId, doctorData, token);

      setMessage("Doctor updated successfully!");
      setEditingDoctorId(null);
      fetchDoctors();
    } catch (error) {
      setError(error.message);
    }
    finally {
      setIsUpdating(false);
    }
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setMessage("");

    if (!name || !email || !password || !specialization || !fee) {
      setMessage("Please fill in all fields");
      return;
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setMessage("Please enter a valid email");
      return;
    }

    if (password.length < 8) {
      setMessage("Password must contain at least 8 characters");
      return;
    }

    if (Number(fee) <= 0 || !Number.isFinite(Number(fee))) {
      setMessage("Enter a valid consultation fee");
      return;
    }

    try{
      
      setIsSubmitting(true);

      const doctorData = {
        name,
        email,
        password,
        specialization,
        consultation_fee: Number(fee),
      };

      await createDoctor(doctorData, token);

      setMessage("Doctor details submitted successfully!");

      setName("");
      setEmail("");
      setPassword("");
      setSpecialization("General");
      setFee("");

      fetchDoctors();
    }
    catch (error){
      setMessage(error.message);
    }
    finally{
      setIsSubmitting(false);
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

        <label>Email</label>
        <input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          placeholder="Enter doctor email"
        />

        <label>Password</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          placeholder="Enter password"
        />

        <label>Specialization</label>
        <select
          value={specialization}
          onChange={(e) => setSpecialization(e.target.value)}
        >
          <option value="General">General</option>
          <option value="Dental">Dental</option>
          <option value="ENT">ENT</option>
          <option value="Skin">Skin</option>
          <option value="Child">Child</option>
        </select>

        <label>Consultation Fee</label>
        <input
          type="number"
          value={fee}
          onChange={(e) => setFee(e.target.value)}
          placeholder="Enter consultation fee"
        />

        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? "Adding Doctor..." : "Add Doctor"}
        </button>
      </form>

      <h3>Existing Doctors</h3>

        {loading && <p>Loading doctors...</p>}

        {error && <p style={{ color: "red" }}>{error}</p>}

        {!loading && !error && doctors.length === 0 && (
          <p>No doctors found.</p>
        )}

        {editingDoctorId !== null && (
           <form onSubmit={handleUpdate}>
             <h3>Edit Doctor Details</h3>

              <label>Doctor Name</label>
              <input
                type="text"
                value={editName}
                onChange={(e) => setEditName(e.target.value)}
              />

              <label>Email</label>
              <input
                type="email"
                value={editEmail}
                onChange={(e) => setEditEmail(e.target.value)}
              />

             <label>Specialization</label>
              <select
                value={editSpecialization}
               onChange={(e) => setEditSpecialization(e.target.value)}
             >
               <option value="General">General</option>
               <option value="Dental">Dental</option>
               <option value="ENT">ENT</option>
               <option value="Skin">Skin</option>
                <option value="Child">Child</option>
             </select>

             <label>Consultation Fee</label>
             <input
               type="number"
               value={editFee}
               onChange={(e) => setEditFee(e.target.value)}
             />

            <button type="submit" disabled={isUpdating}>
              {isUpdating ? "Saving Changes..." : "Save Changes"}
            </button>

            <button
              type="button"
              onClick={() => setEditingDoctorId(null)}
            >
              Cancel
            </button>
          </form>
        )}

      

        {doctors.map((doctor) => (
          <DoctorCard
            key={doctor.id}
            doctor={doctor}
            onEdit={handleEdit}
            onDelete={handleDelete}
            deletingDoctorId={deletingDoctorId}
          />
        ))}

        <div className="pagination">
          <button
           onClick={() => setCurrentPage(currentPage - 1)}
            disabled={currentPage === 1}
          >
           Previous
          </button>

          <span>Page {currentPage}</span>

         <button
           onClick={() => setCurrentPage(currentPage + 1)}
           disabled={!hasNextPage}
          >
           Next
         </button>
        </div>


      {message && <p>{message}</p>}
    </div>
  );
}

export default ManageDoctors;
