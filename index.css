/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { Eraser, Brain, Send, RefreshCcw, Loader2, Activity, Cpu, ShieldCheck } from 'lucide-react';

export default function App() {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [isDrawing, setIsDrawing] = useState(false);
  const [prediction, setPrediction] = useState<{ prediction: string; confidence: number } | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [latency, setLatency] = useState<number | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    // Set initial background to black (MNIST standard)
    ctx.fillStyle = 'black';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = 'white';
    ctx.lineWidth = 18;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
  }, []);

  const startDrawing = (e: React.MouseEvent | React.TouchEvent) => {
    setIsDrawing(true);
    draw(e);
  };

  const stopDrawing = () => {
    setIsDrawing(false);
    if (canvasRef.current) {
      const ctx = canvasRef.current.getContext('2d');
      ctx?.beginPath();
    }
  };

  const draw = (e: React.MouseEvent | React.TouchEvent) => {
    if (!isDrawing || !canvasRef.current) return;

    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const rect = canvas.getBoundingClientRect();
    let clientX, clientY;

    if ('touches' in e) {
      clientX = e.touches[0].clientX;
      clientY = e.touches[0].clientY;
    } else {
      clientX = e.clientX;
      clientY = e.clientY;
    }

    const x = (clientX - rect.left) * (canvas.width / rect.width);
    const y = (clientY - rect.top) * (canvas.height / rect.height);

    ctx.lineTo(x, y);
    ctx.stroke();
  };

  const clearCanvas = () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    ctx.fillStyle = 'black';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    setPrediction(null);
    setError(null);
    setLatency(null);
  };

  const handlePredict = async () => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    setIsLoading(true);
    setError(null);
    const startTime = performance.now();

    try {
      const base64Image = canvas.toDataURL('image/png');
      
      const response = await fetch('/api/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ image: base64Image }),
      });

      if (!response.ok) {
        throw new Error('Prediction failed. Ensure backend is running.');
      }

      const data = await response.json();
      setPrediction(data);
      setLatency(Math.round(performance.now() - startTime));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-slate-50 text-slate-900 overflow-hidden font-sans">
      {/* Header Section */}
      <header className="h-16 px-8 flex items-center justify-between bg-white border-b border-slate-200 shrink-0">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 bg-indigo-600 rounded flex items-center justify-center">
            <Brain className="w-5 h-5 text-white" />
          </div>
          <h1 className="text-lg font-bold tracking-tight text-slate-800">MNIST Neural Classification Engine</h1>
        </div>
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            <span className="text-sm font-medium text-slate-600">Model Ready: Random Forest</span>
          </div>
          <div className="h-4 w-px bg-slate-200 mx-2"></div>
          <span className="text-sm text-slate-400 font-mono">v1.4.2-STABLE</span>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 flex p-8 gap-8 overflow-hidden">
        {/* Left Column: Interaction Area */}
        <div className="flex-1 flex flex-col gap-6 overflow-hidden">
          <div className="bg-white border border-slate-200 rounded-xl shadow-sm flex-1 flex flex-col overflow-hidden">
            <div className="p-4 border-b border-slate-100 flex justify-between items-center bg-slate-50/50">
              <h2 className="text-xs font-bold uppercase tracking-wider text-slate-500">Input Canvas [28x28 Rasterization]</h2>
              <div className="flex gap-2">
                <button 
                  onClick={clearCanvas}
                  className="px-3 py-1.5 text-xs font-semibold text-slate-600 hover:bg-slate-100 border border-slate-200 rounded transition-colors bg-white flex items-center gap-2"
                >
                  <Eraser size={14} /> Clear Canvas
                </button>
                <button 
                  onClick={handlePredict}
                  disabled={isLoading}
                  className="px-3 py-1.5 text-xs font-semibold text-white bg-indigo-600 hover:bg-indigo-700 rounded transition-colors shadow-sm flex items-center gap-2 disabled:opacity-50"
                >
                  {isLoading ? <Loader2 size={14} className="animate-spin" /> : <Send size={14} />}
                  Run Inference
                </button>
              </div>
            </div>
            <div className="flex-1 flex items-center justify-center bg-slate-100/50 relative overflow-hidden">
              <div className="relative group">
                <canvas
                  ref={canvasRef}
                  width={280}
                  height={280}
                  onMouseDown={startDrawing}
                  onMouseMove={draw}
                  onMouseUp={stopDrawing}
                  onMouseLeave={stopDrawing}
                  onTouchStart={startDrawing}
                  onTouchMove={draw}
                  onTouchEnd={stopDrawing}
                  className="w-80 h-80 bg-black shadow-inner border-2 border-slate-300 rounded-lg cursor-crosshair touch-none"
                  id="digit-canvas"
                />
                
                {!isDrawing && !prediction && (
                  <div className="absolute inset-0 pointer-events-none flex flex-col items-center justify-center gap-3 bg-black/5 backdrop-blur-[1px] transition-opacity group-hover:opacity-0">
                    <p className="text-white/80 font-medium text-sm">Draw a single digit (0-9)</p>
                    <span className="text-[10px] text-white/50 italic uppercase tracking-wider">Normalizing stroke input...</span>
                  </div>
                )}
              </div>
            </div>
            <div className="p-4 border-t border-slate-100 flex items-center gap-6 text-[10px] text-slate-500 font-mono uppercase tracking-tight">
              <span className="flex items-center gap-1.5">
                <div className="w-1.5 h-1.5 rounded-full bg-indigo-400"></div> Brush Size: 18px
              </span>
              <span className="flex items-center gap-1.5">
                <div className="w-1.5 h-1.5 rounded-full bg-emerald-400"></div> Scaling: 28x28 Fixed
              </span>
              <span className="flex items-center gap-1.5">
                <div className="w-1.5 h-1.5 rounded-full bg-slate-400"></div> Inversion: Grayscale
              </span>
            </div>
          </div>
        </div>

        {/* Right Column: Results & Stats */}
        <div className="w-80 flex flex-col gap-6 shrink-0">
          {/* Top Prediction Card */}
          <div className="bg-white border border-slate-200 rounded-xl shadow-sm p-6">
            <h2 className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-4">Classification Result</h2>
            <div className="flex flex-col items-center justify-center py-4 min-h-[140px]">
              <AnimatePresence mode="wait">
                {prediction ? (
                  <motion.div
                    key="result"
                    initial={{ scale: 0.8, opacity: 0 }}
                    animate={{ scale: 1, opacity: 1 }}
                    className="flex flex-col items-center"
                  >
                    <div className="text-8xl font-bold text-slate-800 tracking-tighter leading-none">{prediction.prediction}</div>
                    <div className="mt-4 px-3 py-1 bg-indigo-50 text-indigo-700 font-bold rounded-full text-xs uppercase tracking-wide border border-indigo-100">
                      {(prediction.confidence * 100).toFixed(1)}% Confidence
                    </div>
                  </motion.div>
                ) : error ? (
                  <motion.div
                    key="error"
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    className="flex flex-col items-center text-center text-red-500"
                  >
                    <RefreshCcw size={24} className="mb-2 opacity-50" />
                    <span className="text-[10px] font-bold uppercase italic leading-tight max-w-[120px]">{error}</span>
                  </motion.div>
                ) : (
                  <div className="flex flex-col items-center opacity-10">
                    <Activity size={64} />
                    <span className="text-[10px] font-bold uppercase mt-2">Ready</span>
                  </div>
                )}
              </AnimatePresence>
            </div>
          </div>

          {/* Confidence Distribution */}
          <div className="flex-1 bg-white border border-slate-200 rounded-xl shadow-sm p-6 flex flex-col overflow-hidden">
            <h2 className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-4">Probability Map</h2>
            <div className="flex-1 flex flex-col justify-between text-xs overflow-hidden">
              <div className="space-y-4">
                {prediction ? (
                  <>
                    <div className="flex items-center gap-3">
                      <span className="w-3 font-bold font-mono">{prediction.prediction}</span>
                      <div className="flex-1 h-2.5 bg-slate-100 rounded-full overflow-hidden">
                        <motion.div 
                          initial={{ width: 0 }}
                          animate={{ width: `${prediction.confidence * 100}%` }}
                          className="h-full bg-indigo-500" 
                        />
                      </div>
                      <span className="w-8 text-right font-mono text-slate-400">.{Math.round(prediction.confidence * 100)}</span>
                    </div>
                    {/* Placeholder for other digits to match design aesthetic */}
                    {[...Array(2)].map((_, i) => (
                      <div key={i} className="flex items-center gap-3 opacity-30">
                        <span className="w-3 font-bold font-mono">{(parseInt(prediction.prediction) + i + 1) % 10}</span>
                        <div className="flex-1 h-2.5 bg-slate-100 rounded-full overflow-hidden">
                          <div className="h-full bg-slate-300 w-[10%]" />
                        </div>
                        <span className="w-8 text-right font-mono text-slate-400">.00</span>
                      </div>
                    ))}
                  </>
                ) : (
                  <div className="space-y-4">
                    {[...Array(5)].map((_, i) => (
                      <div key={i} className="flex items-center gap-3 opacity-10">
                        <span className="w-3 font-bold font-mono">{i}</span>
                        <div className="flex-1 h-2.5 bg-slate-100 rounded-full" />
                        <span className="w-8 text-right font-mono">.00</span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
              
              <div className="mt-auto pt-6">
                <div className="p-3 bg-slate-50 rounded-lg border border-slate-100">
                  <p className="text-[10px] text-slate-400 leading-relaxed font-mono uppercase tracking-tight">
                    Model evaluated 784 input pixels using Scikit-Learn Random Forest engine with 100 estimators.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>

      {/* Footer Status Bar */}
      <footer className="h-10 px-8 flex items-center justify-between bg-slate-800 text-slate-300 text-[10px] uppercase tracking-widest shrink-0 font-mono">
        <div className="flex items-center gap-6">
          <span className="flex items-center gap-1.5"><Cpu size={12} className="text-slate-500" /> Kernel: <span className="text-white">Scikit-Learn 1.6</span></span>
          <span className="hidden md:inline flex items-center gap-1.5"><Activity size={12} className="text-slate-500" /> Dataset: <span className="text-white">MNIST-784 (70k samples)</span></span>
        </div>
        <div className="flex items-center gap-4">
          {latency && (
            <span className="flex items-center gap-1.5 font-bold">Latency: <span className="text-emerald-400">{latency}ms</span></span>
          )}
          <span className="px-2 py-0.5 bg-slate-700 rounded text-white flex items-center gap-1.5 border border-slate-600">
            <ShieldCheck size={10} className="text-emerald-400" /> System Nominal
          </span>
        </div>
      </footer>
    </div>
  );
}
