import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

// The app calls the API at the relative path /api (VITE_API_URL, see .env.example).
// In production, Nginx proxies /api to the backend; in dev, Vite does the same
// to a local FastAPI. Never put secrets in VITE_* variables: they are shipped
// to the browser.
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    proxy: {
      "/api": {
        target: "http://localhost:8000",
        rewrite: (path) => path.replace(/^\/api/, ""),
      },
    },
  },
});
