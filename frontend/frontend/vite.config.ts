
import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'
import viteTsconfigPaths from 'vite-tsconfig-paths';

export default ({ mode }) => {
  process.env = {...process.env, ...loadEnv(mode, process.cwd())};

  return defineConfig({
    plugins: [react(), viteTsconfigPaths()],
    server: {
      host: process.env.FRONTEND_HOST,
      port: parseInt(process.env.FRONTEND_PORT),
      // hmr: {
      //   host: process.env.FRONTEND_HOST,  // http://frontend:8000/api
      //   clientPort: parseInt(process.env.FRONTEND_PORT_HMR)
      // },
      watch: {
        usePolling: true,
      },
    },
  });

}
