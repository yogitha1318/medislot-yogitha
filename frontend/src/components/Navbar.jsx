
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function Navbar() {
    const { user, isAuthenticated, logout } = useAuth();
    const navigate = useNavigate();

    function handleLogout() {
        logout();
        navigate("/login");
    }

    return (
        <nav>
            <h2>MediSlot</h2>

            <div>
                {isAuthenticated && user.role === "patient" && (
                    <>
                       <Link to="/doctors">Find Doctors</Link>
                       <Link to="/appointments">My Appointments</Link>
                    </>
                )}

                {isAuthenticated && user.role === "doctor" && (
                   <Link to="/doctor/schedule">My Schedule</Link>
                )}

                {isAuthenticated && user.role === "admin" && (
                    <Link to="/admin/doctors">Manage Doctors</Link>
                )}

                <Link to="/contact">Contact</Link>

                {isAuthenticated ? (
                    <>
                        <span className="welcome-message">Welcome, {user.name}</span>
                        <button onClick={handleLogout}>
                            Logout
                        </button>
                    </>
                ) : (
                    <>
                        <Link to="/login">Login</Link>
                        <Link to="/register">Register</Link>
                    </>
                )}
            </div>
        </nav>
    );
}

export default Navbar;
