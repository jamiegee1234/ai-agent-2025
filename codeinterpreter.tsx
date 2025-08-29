import React, { useState, useCallback } from 'react';
import { executeCode, CodeExecutionResult } from '../services/geminiService';
import Spinner from './Spinner';
import Card from './Card';

const CodeInterpreter: React.FC = () => {
  const [prompt, setPrompt] = useState<string>('');
  const [result, setResult] = useState<CodeExecutionResult | null>(null);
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
    setResult(null);
    try {
      const executionResult = await executeCode(prompt);
      setResult(executionResult);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred.');
    } finally {
      setLoading(false);
    }
  }, [prompt]);
  
  const CodeIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4" />
    </svg>
  );

  return (
    <Card>
      <div className="p-6">
        <h2 className="text-2xl font-semibold text-white mb-4">Code Interpreter</h2>
        <p className="text-gray-400 mb-6">Describe a task, and the AI will write and execute Python code to solve it. Great for complex calculations, data analysis, and more.</p>
        
        <form onSubmit={handleSubmit}>
          <textarea
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="e.g., Calculate the factorial of 15 and explain the result."
            className="w-full h-32 p-3 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-500 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading || !prompt}
            className="mt-4 w-full flex justify-center items-center gap-2 px-4 py-3 bg-indigo-600 text-white font-semibold rounded-md hover:bg-indigo-700 disabled:bg-gray-600 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? <><Spinner /> Executing...</> : <><CodeIcon /> Execute Code</>}
          </button>
        </form>

        {error && <div className="mt-6 p-4 bg-red-900/50 border border-red-700 text-red-300 rounded-md">{error}</div>}

        {(loading || result) && (
            <div className="mt-6">
                <h3 className="text-xl font-semibold text-white mb-3">Result</h3>
                <div className="p-4 bg-gray-900 border border-gray-700 rounded-md min-h-[100px] whitespace-pre-wrap font-mono text-sm">
                    {loading ? (
                        <div className="flex justify-center items-center h-full"><Spinner /></div>
                    ) : (
                        <p className="text-gray-300">{result?.text}</p>
                    )}
                </div>
            </div>
        )}
      </div>
    </Card>
  );
};

export default CodeInterpreter;
