import path from "node:path"
import { defineConfig } from "vite"
import react from "@vitejs/plugin-react"
import tailwindcss from "@tailwindcss/vite"

// The FastAPI server mounts the bundle at /directory (see dashboard/server.py),
// so all asset URLs and the API path are prefixed accordingly.
export default defineConfig({
  base: "/directory/",
  plugins: [react(), tailwindcss()],
  resolve: {
    alias: { "@": path.resolve(__dirname, "./src") },
  },
  build: {
    outDir: "../static",
    emptyOutDir: true,
  },
  server: {
    proxy: {
      "/directory/api": "http://127.0.0.1:8000",
    },
  },
})
