import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

// The API base URL is read in the app from the public variable VITE_API_URL
// (see .env.example). Never put secrets in VITE_* variables: they are shipped
// to the browser.
export default defineConfig({
  plugins: [react(), tailwindcss()],
});
