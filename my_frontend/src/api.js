import axios from "axios";
import APP_CONFIG from "./config";

const api = axios.create({
  baseURL: `${APP_CONFIG.api.baseURL}/api/`,
  timeout: APP_CONFIG.api.timeout,
});

// Add request interceptor
api.interceptors.request.use(
  (config) => {
    if (APP_CONFIG.errors.logToConsole) {
      console.log(`API Request: ${config.method.toUpperCase()} ${config.url}`);
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  },
);

// Add response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    if (APP_CONFIG.errors.logToConsole) {
      console.error("API Error:", error.message);
    }
    return Promise.reject(error);
  },
);

export default api;
