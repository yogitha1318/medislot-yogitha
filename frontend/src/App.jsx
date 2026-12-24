
import Layout from "./Layout";
import DoctorCard from "./components/DoctorCard";
import "./App.css"
const doctors = [
    {
        id: 1,
        name: "Dr. Ravi",
        specialization: "Cardiology",
        fee: 500
    },
    {
        id: 2,
        name: "Dr. Divya",
        specialization: "Dermatology",
        fee: 700
    },
    {
        id: 3,
        name: "Dr. Priya",
        specialization: "Pediatrics",
        fee: 600
    }
];

function App() {
    return (
        <Layout>
            <section id="doctors">
                <h1>Available Doctors</h1>

                <div className="doctor-list">
                    {doctors.map((doctor) => (
                        <DoctorCard
                            key={doctor.id}
                            name={doctor.name}
                            specialization={doctor.specialization}
                            fee={doctor.fee}
                        />
                    ))}
                </div>
            </section>
        </Layout>
    );
}

export default App;
