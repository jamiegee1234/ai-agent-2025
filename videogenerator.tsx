
import React, { useState } from 'react';
import Card from './Card';
import Spinner from './Spinner';

const VideoGenerator: React.FC = () => {
  const [prompt, setPrompt] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);
  const [showInfo, setShowInfo] = useState<boolean>(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!prompt.trim()) return;

    setLoading(true);
    setShowInfo(false);

    // Simulate API call
    setTimeout(() => {
      setLoading(false);
      setShowInfo(true);
    }, 1500);
  };

  const VideoIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
    </svg>
  );
  
  const InfoIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2" viewBox="0 0 20 20" fill="currentColor">
      <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd" />
    </svg>
  );

  return (
    <Card>
      <div className="p-6">
        <h2 className="text-2xl font-semibold text-white mb-4">Text-to-Video Generation</h2>
        <p className="text-gray-400 mb-6">Create a short video from a text description. Describe the scene, characters, and actions you want to see.</p>
        
        <form onSubmit={handleSubmit}>
          <textarea
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="e.g., A robot surfing on a giant wave on a planet with two suns."
            className="w-full h-32 p-3 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-500 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading || !prompt}
            className="mt-4 w-full flex justify-center items-center gap-2 px-4 py-3 bg-indigo-600 text-white font-semibold rounded-md hover:bg-indigo-700 disabled:bg-gray-600 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? <><Spinner /> Generating...</> : <><VideoIcon /> Generate Video</>}
          </button>
        </form>

        <div className="mt-6">
            <h3 className="text-xl font-semibold text-white mb-3">Result</h3>
            <div className="w-full aspect-video bg-gray-900 border border-gray-700 rounded-md flex items-center justify-center">
              {loading && <Spinner />}
              {showInfo && !loading && (
                <div className="p-4 text-center">
                    <div className="mx-auto bg-blue-900/50 border border-blue-700 text-blue-300 rounded-md p-4 flex items-center">
                        <InfoIcon />
                        <span>
                            Text-to-Video generation is not currently supported by the public Gemini API. <br/> This UI is a placeholder for future integration.
                        </span>
                    </div>
                </div>
              )}
            </div>
        </div>
      </div>
    </Card>
  );
};

export default VideoGenerator;
