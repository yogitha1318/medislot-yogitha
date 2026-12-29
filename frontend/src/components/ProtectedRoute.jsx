
import { Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function ProtectedRoute({ children, allowedRoles }) {
    const { isAuthenticated, user } = useAuth();

    // Check whether the user is logged in
    if (!isAuthenticated) {
        return <Navigate to="/login" replace />;
    }

    // Check whether the user's role is allowed
    if (allowedRoles && !allowedRoles.includes(user.role)) {
        if (user.role === "admin") {
            return <Navigate to="/admin/doctors" replace />;
        }

        if (user.role === "doctor") {
            return <Navigate to="/doctor/schedule" replace />;
        }

        return <Navigate to="/doctors" replace />;
    }

    return children;
}

export default ProtectedRoute;
