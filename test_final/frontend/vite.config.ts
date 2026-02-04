import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',  // Используем 127.0.0.1 вместо localhost
        changeOrigin: true,
        secure: false,
        ws: true,
        configure: (proxy, options) => {
          // Отладка прокси
          proxy.on('error', (err, req, res) => {
            console.error('[Proxy Error]', err.message);
          });
          proxy.on('proxyReq', (proxyReq, req, res) => {
            console.log('[Proxy] Forwarding:', req.method, req.url);
          });
        }
      }
    }
  }
})