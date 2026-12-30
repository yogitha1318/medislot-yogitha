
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
                <Link to="/">Home</Link>
                <Link to="/doctors">Doctors</Link>
                <Link to="/appointments">Appointments</Link>
                <a href="#contact">Contact</a>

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
