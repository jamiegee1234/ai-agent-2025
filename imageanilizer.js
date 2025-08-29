
import React, { useState, useCallback } from 'react';
import { analyzeImage } from '../services/geminiService';
import Spinner from './Spinner';
import Card from './Card';

// Helper to convert file to base64
const toBase64 = (file: File): Promise<string> => new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.readAsDataURL(file);
    reader.onload = () => {
        if (typeof reader.result === 'string') {
            // remove data:mime/type;base64, prefix
            resolve(reader.result.split(',')[1]);
        } else {
            reject(new Error('Failed to read file as base64 string.'));
        }
    };
    reader.onerror = error => reject(error);
});


const ImageAnalyzer: React.FC = () => {
  const [prompt, setPrompt] = useState<string>('');
  const [imageFile, setImageFile] = useState<File | null>(null);
  const [imagePreview, setImagePreview] = useState<string | null>(null);
  const [result, setResult] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const handleImageChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setImageFile(file);
      const previewUrl = URL.createObjectURL(file);
      setImagePreview(previewUrl);
      setError(null);
    }
  };
  
  const handleSubmit = useCallback(async (e: React.FormEvent) => {
    e.preventDefault();
    if (!prompt.trim() || !imageFile) {
        setError('Image and prompt are required.');
        return;
    }
    setLoading(true);
    setError(null);
    setResult('');
    
    try {
        const imageBase64 = await toBase64(imageFile);
        const analysisResult = await analyzeImage(prompt, imageBase64, imageFile.type);
        setResult(analysisResult);
    } catch (err) {
        setError(err instanceof Error ? err.message : 'An unknown error occurred.');
    } finally {
        setLoading(false);
    }
  }, [prompt, imageFile]);

  const UploadIcon = () => (
    <svg className="w-8 h-8 mb-4 text-gray-500 dark:text-gray-400" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 20 16">
        <path stroke="currentColor" strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 13h3a3 3 0 0 0 0-6h-.025A5.56 5.56 0 0 0 16 6.5 5.5 5.5 0 0 0 5.207 5.021C5.137 5.017 5.071 5 5 5a4 4 0 0 0 0 8h2.167M10 15V6m0 0L8 8m2-2 2 2"/>
    </svg>
  );

  return (
    <Card>
      <div className="p-6">
        <h2 className="text-2xl font-semibold text-white mb-4">Image Analysis</h2>
        <p className="text-gray-400 mb-6">Upload an image and ask Gemini a question about it. Useful for image recognition, description, and more.</p>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <label htmlFor="file-upload" className="block text-sm font-medium text-gray-300 mb-2">Upload Image</label>
            <div className="mt-1 flex justify-center px-6 pt-5 pb-6 border-2 border-gray-600 border-dashed rounded-md">
                {imagePreview ? (
                     <div className="relative group">
                        <img src={imagePreview} alt="Preview" className="max-h-60 rounded-md" />
                         <label htmlFor="file-upload" className="absolute inset-0 flex items-center justify-center bg-black bg-opacity-50 text-white font-semibold cursor-pointer opacity-0 group-hover:opacity-100 transition-opacity">
                            Change Image
                        </label>
                     </div>
                ) : (
                    <label htmlFor="file-upload" className="space-y-1 text-center cursor-pointer">
                        <UploadIcon/>
                        <div className="flex text-sm text-gray-500">
                            <span className="relative rounded-md font-medium text-indigo-400 hover:text-indigo-500">
                                <span>Upload a file</span>
                            </span>
                            <p className="pl-1">or drag and drop</p>
                        </div>
                        <p className="text-xs text-gray-500">PNG, JPG, GIF up to 10MB</p>
                    </label>
                )}
                 <input id="file-upload" name="file-upload" type="file" className="sr-only" onChange={handleImageChange} accept="image/*" disabled={loading}/>
            </div>
          </div>
          
          <div>
            <label htmlFor="prompt" className="block text-sm font-medium text-gray-300 mb-2">Your Question</label>
            <input
              id="prompt"
              type="text"
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              placeholder="e.g., Describe this image in detail."
              className="w-full p-3 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-500 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition"
              disabled={loading}
            />
          </div>
          
          <button
            type="submit"
            disabled={loading || !prompt || !imageFile}
            className="w-full flex justify-center items-center gap-2 px-4 py-3 bg-indigo-600 text-white font-semibold rounded-md hover:bg-indigo-700 disabled:bg-gray-600 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? <><Spinner /> Analyzing...</> : 'Analyze Image'}
          </button>
        </form>

        {error && <div className="mt-6 p-4 bg-red-900/50 border border-red-700 text-red-300 rounded-md">{error}</div>}

        {(loading || result) && (
            <div className="mt-6">
                <h3 className="text-xl font-semibold text-white mb-3">Analysis Result</h3>
                <div className="p-4 bg-gray-800 border border-gray-700 rounded-md min-h-[100px] whitespace-pre-wrap">
                    {loading ? <div className="flex justify-center items-center h-full"><Spinner /></div> : <p className="text-gray-300">{result}</p>}
                </div>
            </div>
        )}
      </div>
    </Card>
  );
};

export default ImageAnalyzer;
