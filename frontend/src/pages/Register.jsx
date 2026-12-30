
import { useState } from "react";
import { Link } from "react-router-dom";
import { registerUser } from "../services/api";

function Register() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("patient");

  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  // Check password requirements
  const passwordChecks = [
    {
      label: "At least 8 characters",
      valid: password.length >= 8,
    },
    {
      label: "One uppercase letter",
      valid: /[A-Z]/.test(password),
    },
    {
      label: "One lowercase letter",
      valid: /[a-z]/.test(password),
    },
    {
      label: "One digit",
      valid: /[0-9]/.test(password),
    },
    {
      label: "One special character",
      valid: /[^a-zA-Z0-9]/.test(password),
    },
  ];

  // Calculate password strength
  const strength = passwordChecks.filter(
    (check) => check.valid
  ).length;

  let strengthLabel = "Very weak";
  let strengthColor = "#dc2626";

  if (strength >= 5) {
    strengthLabel = "Strong";
    strengthColor = "#16a34a";
  } else if (strength >= 3) {
    strengthLabel = "Medium";
    strengthColor = "#d97706";
  } else if (strength >= 1) {
    strengthLabel = "Weak";
    strengthColor = "#dc2626";
  }

  async function handleSubmit(e) {
    e.preventDefault();

    setError("");
    setMessage("");

    // Step 1: Frontend validation
    if (!name || !email || !password) {
      setError("Please fill in all fields");
      return;
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setError("Enter a valid email address");
      return;
    }

    if (password.length < 8) {
      setError("Password must contain at least 8 characters");
      return;
    }

    if (!/[A-Z]/.test(password)) {
      setError("Password must contain an uppercase letter");
      return;
    }

    if (!/[a-z]/.test(password)) {
      setError("Password must contain a lowercase letter");
      return;
    }

    if (!/[0-9]/.test(password)) {
      setError("Password must contain a digit");
      return;
    }

    if (!/[^a-zA-Z0-9]/.test(password)) {
      setError("Password must contain a special character");
      return;
    }

    try {
      setLoading(true);

      // Step 2: Send registration details to backend
      await registerUser({
        name,
        email,
        password,
        role,
      });

      // Step 3: Display success message
      setMessage("Registration successful! Please log in.");

      // Step 4: Clear form fields
      setName("");
      setEmail("");
      setPassword("");
      setRole("patient");

    } catch (err) {
      setError(err.message);

    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <h2>Create MediSlot Account</h2>

      <form onSubmit={handleSubmit}>
        <label>Full Name</label>
        <input
          type="text"
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Enter your name"
        />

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
          placeholder="Create password"
        />

        {/* Live password strength meter */}
        {password.length > 0 && (
          <div style={{ marginTop: "10px", marginBottom: "15px" }}>
            <p style={{ fontWeight: "bold", marginBottom: "8px" }}>
              Password strength: {strengthLabel}
            </p>

            <div style={{
              display: "flex",
              gap: "5px",
              marginBottom: "10px"
            }}>
              {passwordChecks.map((check, index) => (
                <div
                  key={index}
                  style={{
                    flex: 1,
                    height: "7px",
                    borderRadius: "5px",
                    backgroundColor: check.valid
                      ? strengthColor
                      : "#ddd"
                  }}
                />
              ))}
            </div>

            <ul style={{
              listStyle: "none",
              padding: 0,
              margin: 0,
              fontSize: "13px"
            }}>
              {passwordChecks.map((check, index) => (
                <li
                  key={index}
                  style={{
                    color: check.valid ? "#16a34a" : "#dc2626",
                    marginBottom: "4px"
                  }}
                >
                  {check.valid ? "✓" : "✗"} {check.label}
                </li>
              ))}
            </ul>
          </div>
        )}

        <label>Role</label>
        <select
          value={role}
          onChange={(e) => setRole(e.target.value)}
        >
          <option value="patient">Patient</option>
          <option value="doctor">Doctor</option>
        </select>

        <button type="submit" disabled={loading}>
          {loading ? "Registering..." : "Register"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}
      {message && <p className="success">{message}</p>}

      <p className="auth-link">
        Already registered? <Link to="/login">Login</Link>
      </p>
    </div>
  );
}

export default Register;
