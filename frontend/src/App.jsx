
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";

import Layout from "./Layout";

import Login from "./pages/Login";
import Register from "./pages/Register";
import FindDoctor from "./pages/FindDoctor";
import DoctorSlots from "./pages/DoctorSlots";
import MyAppointments from "./pages/MyAppointments";
import DoctorSchedule from "./pages/DoctorSchedule";
import ManageDoctors from "./pages/ManageDoctors";

import "./App.css";

function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Navigate to="/login" />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/doctors" element={<FindDoctor />} />
          <Route path="/doctors/:doctorId/slots" element={<DoctorSlots />} />
          <Route path="/appointments" element={<MyAppointments />} />
          <Route path="/doctor/schedule" element={<DoctorSchedule />} />
          <Route path="/admin/doctors" element={<ManageDoctors />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  );
}

export default App;



// import Layout from "./Layout";
// import DoctorCard from "./components/DoctorCard";
// import "./App.css"
// const doctors = [
//     {
//         id: 1,
//         name: "Dr. Ravi",
//         specialization: "Cardiology",
//         fee: 500
//     },
//     {
//         id: 2,
//         name: "Dr. Divya",
//         specialization: "Dermatology",
//         fee: 700
//     },
//     {
//         id: 3,
//         name: "Dr. Priya",
//         specialization: "Pediatrics",
//         fee: 600
//     }
// ];

// function App() {
//     return (
//         <Layout>
//             <section id="doctors">
//                 <h1>Available Doctors</h1>

//                 <div className="doctor-list">
//                     {doctors.map((doctor) => (
//                         <DoctorCard
//                             key={doctor.id}
//                             name={doctor.name}
//                             specialization={doctor.specialization}
//                             fee={doctor.fee}
//                         />
//                     ))}
//                 </div>
//             </section>
//         </Layout>
//     );
// }

// export default App;
