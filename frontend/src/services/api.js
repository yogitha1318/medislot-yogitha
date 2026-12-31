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


// Get all doctors (with pagination and filters)
export function getDoctors(params = {}, token) {
  const queryParams = new URLSearchParams(params).toString();

  return apiRequest(`/doctors/?${queryParams}`, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}

// Get doctor by ID
export function getDoctorById(doctorId, token) {
  return apiRequest(`/doctors/${doctorId}`, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}

// Create doctor
export function createDoctor(doctorData, token) {
  return apiRequest("/doctors/", {
    method: "POST",
    body: JSON.stringify(doctorData),
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}

// Update doctor
export function updateDoctor(doctorId, doctorData, token) {
  return apiRequest(`/doctors/${doctorId}`, {
    method: "PUT",
    body: JSON.stringify(doctorData),
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}

// Delete doctor
export function deleteDoctor(doctorId, token) {
  return apiRequest(`/doctors/${doctorId}`, {
    method: "DELETE",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}

// Get Doctor SLots
export function getDoctorSlots(doctorId, slotDate, token) {
  return apiRequest(
    `/doctors/${doctorId}/slots?slot_date=${slotDate}`,
    {
      method: "GET",
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );
}

export function bookAppointment(appointmentData, token) {
  return apiRequest("/appointments/", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(appointmentData),
  });
}

export function getMyAppointments(token) {
  return apiRequest("/appointments/me", {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}