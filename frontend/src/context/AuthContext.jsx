
import { createContext, useContext, useState } from "react";
import { getCurrentUser } from "../services/api";

// Create authentication context
const AuthContext = createContext();

// Provider component
export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    const savedUser = localStorage.getItem("user");
    return savedUser ? JSON.parse(savedUser) : null;
  });

  const [token, setToken] = useState(() => {
    return localStorage.getItem("access_token");
  });

  // Check whether user is logged in
  const isAuthenticated = !!token && !!user;

  // Login function
  async function login(email, password) {
    const tokenData = await import("../services/api").then((api) =>
      api.loginUser({ email, password })
    );

    localStorage.setItem("access_token", tokenData.access_token);
    setToken(tokenData.access_token);

    const userData = await getCurrentUser(tokenData.access_token);

    localStorage.setItem("user", JSON.stringify(userData));
    setUser(userData);

    return userData;
  }

  // Logout function
  function logout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("user");

    setToken(null);
    setUser(null);
  }

  return (
    <AuthContext.Provider
      value={{
        user,
        token,
        isAuthenticated,
        login,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

// Custom hook to access authentication context
export function useAuth() {
  return useContext(AuthContext);
}
