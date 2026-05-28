/**
 * Frontend Configuration
 * API endpoints and app settings
 */

const APP_CONFIG = {
  api: {
    baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000",
    timeout: 30000,
  },
  errors: {
    logToConsole: import.meta.env.DEV || false,
  },
};

export default APP_CONFIG;
