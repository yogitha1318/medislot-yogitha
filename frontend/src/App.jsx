
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import ProtectedRoute from "./components/ProtectedRoute";

import { lazy, Suspense } from "react";

import Layout from "./Layout";

import Login from "./pages/Login";
import Register from "./pages/Register";
import FindDoctor from "./pages/FindDoctor";
import DoctorSlots from "./pages/DoctorSlots";
import MyAppointments from "./pages/MyAppointments";
import DoctorSchedule from "./pages/DoctorSchedule";
import Contact from "./pages/Contact";
// import ManageDoctors from "./pages/ManageDoctors";
const ManageDoctors = lazy(() => import("./pages/ManageDoctors"));

import "./App.css";

function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Suspense fallback={<p>Loading page...</p>}>
        <Routes>
          <Route path="/" element={<Navigate to="/login" />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          {/* Patient routes */}
          <Route path="/doctors" element={
            <ProtectedRoute allowedRoles={["patient"]}>
            <FindDoctor />
            </ProtectedRoute>} />
          <Route
            path="/doctors/:doctorId/slots"
            element={
              <ProtectedRoute allowedRoles={["patient"]}>
                <DoctorSlots />
              </ProtectedRoute>
            }
          />

          <Route
            path="/appointments"
            element={
              <ProtectedRoute allowedRoles={["patient"]}>
                <MyAppointments />
              </ProtectedRoute>
            }
          />

          {/* Doctor route */}
          <Route
            path="/doctor/schedule"
            element={
              <ProtectedRoute allowedRoles={["doctor"]}>
                <DoctorSchedule />
              </ProtectedRoute>
            }
          />

          <Route path="/contact" element={<Contact />} />

          {/* Admin route */}
          <Route
            path="/admin/doctors"
            element={
              <ProtectedRoute allowedRoles={["admin"]}>
                <ManageDoctors />
              </ProtectedRoute>
            }
          />
        </Routes>
        </Suspense>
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
