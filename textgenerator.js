
import React, { useState, useCallback } from 'react';
import { generateText } from '../services/geminiService';
import Spinner from './Spinner';
import Card from './Card';

const TextGenerator: React.FC = () => {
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
      const generatedText = await generateText(prompt);
      setResult(generatedText);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred.');
    } finally {
      setLoading(false);
    }
  }, [prompt]);

  return (
    <Card>
      <div className="p-6">
        <h2 className="text-2xl font-semibold text-white mb-4">Text Generation</h2>
        <p className="text-gray-400 mb-6">Enter a prompt and let Gemini craft a response for you. Great for content creation, brainstorming, and more.</p>
        
        <form onSubmit={handleSubmit}>
          <textarea
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="e.g., Write a short, catchy product description for a new type of smart watch."
            className="w-full h-32 p-3 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-500 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading || !prompt}
            className="mt-4 w-full flex justify-center items-center gap-2 px-4 py-3 bg-indigo-600 text-white font-semibold rounded-md hover:bg-indigo-700 disabled:bg-gray-600 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? <><Spinner /> Generating...</> : 'Generate Text'}
          </button>
        </form>

        {error && <div className="mt-6 p-4 bg-red-900/50 border border-red-700 text-red-300 rounded-md">{error}</div>}

        {(loading || result) && (
            <div className="mt-6">
                <h3 className="text-xl font-semibold text-white mb-3">Result</h3>
                <div className="p-4 bg-gray-800 border border-gray-700 rounded-md min-h-[100px] whitespace-pre-wrap">
                    {loading ? <div className="flex justify-center items-center h-full"><Spinner /></div> : <p className="text-gray-300">{result}</p>}
                </div>
            </div>
        )}
      </div>
    </Card>
  );
};

export default TextGenerator;
