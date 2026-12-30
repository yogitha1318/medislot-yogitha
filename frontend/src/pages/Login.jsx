
import { useState, useEffect } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [remainingSeconds, setRemainingSeconds] = useState(null);

  const navigate = useNavigate();
  const { login } = useAuth();

  // Update lockout countdown every second
  useEffect(() => {
    if (remainingSeconds === null || remainingSeconds <= 0) {
      return;
    }

    const timer = setInterval(() => {
      setRemainingSeconds((previous) =>
        previous <= 1 ? 0 : previous - 1
      );
    }, 1000);

    return () => clearInterval(timer);
  }, [remainingSeconds]);

  // Convert seconds into MM:SS format
  const minutes = Math.floor((remainingSeconds || 0) / 60);
  const seconds = (remainingSeconds || 0) % 60;

  async function handleSubmit(e) {
    e.preventDefault();

    setError("");
    setRemainingSeconds(null);

    if (!email || !password) {
      setError("Please fill in all fields");
      return;
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setError("Please enter a valid email");
      return;
    }

    try {
      setLoading(true);

      // Authenticate using AuthContext
      const user = await login(email, password);

      // Navigate based on user role
      if (user.role === "admin") {
        navigate("/admin/doctors");
      } else if (user.role === "doctor") {
        navigate("/doctor/schedule");
      } else {
        navigate("/doctors");
      }

    } catch (err) {
      setError(err.message);

      // Check whether account is locked
      if (err.status === 423) {
        setRemainingSeconds(err.remainingSeconds ?? 900);
      }

    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <h2>Login to MediSlot</h2>

      <form onSubmit={handleSubmit}>
        <label>Email</label>
        <input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          placeholder="Enter your email"
        />

        <label>Password</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          placeholder="Enter your password"
        />

        <button type="submit" disabled={loading}>
          {loading ? "Logging in..." : "Login"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {remainingSeconds !== null && remainingSeconds > 0 && (
        <p className="error">
          Time remaining: {String(minutes).padStart(2, "0")}:
          {String(seconds).padStart(2, "0")}
        </p>
      )}

      {remainingSeconds === 0 && (
        <p>
          Lockout period has ended. You can try logging in again.
        </p>
      )}

      <p className="auth-link">
        Don't have an account? <Link to="/register">Register</Link>
      </p>
    </div>
  );
}

export default Login;
