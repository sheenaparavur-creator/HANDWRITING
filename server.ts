/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import express from 'express';
import { createServer as createViteServer } from 'vite';
import { spawn } from 'child_process';
import path from 'path';

async function startServer() {
  const app = express();
  const PORT = 3000;
  const PYTHON_PORT = 3001;

  console.log('Starting Python FastAPI server...');
  
  // Attempt to start the Python backend
  // We use 3001 for the internal Python API, and 3000 for the main Express/Vite server
  const pythonProcess = spawn('python3', ['-m', 'uvicorn', 'app:app', '--port', PYTHON_PORT.toString(), '--host', '127.0.0.1'], {
    stdio: 'inherit',
    env: { ...process.env, PORT: PYTHON_PORT.toString() }
  });

  pythonProcess.on('error', (err) => {
    console.error('Failed to start Python process:', err.message);
    console.log('Ensure python3, uvicorn, and fastapi are installed.');
  });

  // Vite middleware for development
  if (process.env.NODE_ENV !== 'production') {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    // Production: serve static files from dist
    const distPath = path.join(process.cwd(), 'dist');
    app.use(express.static(distPath));
    app.get('*', (req, res) => {
      res.sendFile(path.join(distPath, 'index.html'));
    });
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`Main server running on http://localhost:${PORT}`);
    console.log(`Proxying /api to Python server on port ${PYTHON_PORT}`);
  });
}

startServer().catch((err) => {
  console.error('Error starting server:', err);
});
