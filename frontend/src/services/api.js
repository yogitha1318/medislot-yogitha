/** File that sends requests to FastAPI instead of repeating fetch(). */

// Backend Address(FastApi origin)
const API_BASE_URL = "http://localhost:8000";

// Common function to communicate with backend
async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
  });

  const data = await response.json();

  if (!response.ok) {
    const error = new Error(
      typeof data.detail === "string" 
      ? data.detail
      : data.detail?.message || "Something went wrong"

    );
    error.status = response.status;
    error.remainingSeconds = data.detail?.remaining_seconds;
    throw error;
    // throw new Error(data.detail || "Something went wrong");
  }

  return data;
}

// Register user
export function registerUser(userData) {
  return apiRequest("/auth/register", {
    method: "POST",
    body: JSON.stringify(userData),
  });
}

// Login user
export function loginUser(credentials) {
  return apiRequest("/auth/login", {
    method: "POST",
    body: JSON.stringify(credentials),
  });
}

// Get logged-in user details
export function getCurrentUser(token) {
  return apiRequest("/auth/me", {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}