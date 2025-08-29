import React, { useState, useCallback } from 'react';
import { generateImage } from '../services/geminiService';
import Spinner from './Spinner';
import Card from './Card';

const ImageGenerator: React.FC = () => {
  const [prompt, setPrompt] = useState<string>('');
  const [result, setResult] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = useCallback(async (e: React.FormEvent) => {
    e.preventDefault();
    if (!prompt.trim()) {
      setError('Prompt cannot be empty.');
      return;
    }
    setLoading(true);
    setError(null);
    setResult('');
    try {
      const imageUrl = await generateImage(prompt);
      setResult(imageUrl);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred.');
    } finally {
      setLoading(false);
    }
  }, [prompt]);
  
  const ImageIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
    </svg>
  );

  return (
    <Card>
      <div className="p-6">
        <h2 className="text-2xl font-semibold text-white mb-4">Image Generation (Imagen)</h2>
        <p className="text-gray-400 mb-6">Enter a prompt to create a unique image with AI. Be as descriptive as you like.</p>
        
        <form onSubmit={handleSubmit}>
          <textarea
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="e.g., A photorealistic portrait of a cat wearing a tiny wizard hat, sitting in a library."
            className="w-full h-24 p-3 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-500 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading || !prompt}
            className="mt-4 w-full flex justify-center items-center gap-2 px-4 py-3 bg-indigo-600 text-white font-semibold rounded-md hover:bg-indigo-700 disabled:bg-gray-600 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? <><Spinner /> Generating...</> : <><ImageIcon/> Generate Image</>}
          </button>
        </form>

        {error && <div className="mt-6 p-4 bg-red-900/50 border border-red-700 text-red-300 rounded-md">{error}</div>}

        {(loading || result) && (
            <div className="mt-6">
                <h3 className="text-xl font-semibold text-white mb-3">Result</h3>
                <div className="w-full aspect-square bg-gray-900 border border-gray-700 rounded-md flex items-center justify-center overflow-hidden">
                    {loading ? <Spinner /> : <img src={result} alt={prompt} className="w-full h-full object-contain" />}
                </div>
            </div>
        )}
      </div>
    </Card>
  );
};

export default ImageGenerator;
