
function DoctorCard(props) {
    return (
        <div className="doctor-card">

            <h3>{props.name}</h3>

            <p>
                Specialization: {props.specialization}
            </p>

            <p>
                Consultation Fee: ₹{props.fee}
            </p>

            <button>Book Appointment</button>

        </div>
    );
}

export default DoctorCard;
