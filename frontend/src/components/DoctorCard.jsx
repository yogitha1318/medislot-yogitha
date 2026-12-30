
function DoctorCard({ doctor, onEdit, onDelete, deletingDoctorId }) {
  return (
    <div className="doctor-card">
      <h4>{doctor.user.name}</h4>
      <p>Email: {doctor.user.email}</p>
      <p>Specialization: {doctor.specialization}</p>
      <p>Consultation Fee: ₹{doctor.consultation_fee}</p>

      <button onClick={() => onEdit(doctor)}>
        Edit Doctor
      </button>

      <button
        onClick={() => onDelete(doctor.id)}
        disabled={deletingDoctorId === doctor.id}
      >
        {deletingDoctorId === doctor.id ? "Deleting..." : "Delete Doctor"}
      </button>
    </div>
  );
}

export default DoctorCard;
