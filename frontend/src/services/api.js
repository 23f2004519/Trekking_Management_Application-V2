import axios from "axios";

// Create one axios instance for all API requests
const api = axios.create({
  baseURL: "http://localhost:5000/api",
});

// Add JWT token automatically before every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");

  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }

  return config;
});

export default api;