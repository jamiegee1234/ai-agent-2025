import React, { useState, useCallback } from 'react';
import { generateText, performWebSearch, WebSearchResult, FileInput } from '../services/geminiService';
import Spinner from './Spinner';
import Card from './Card';

type Tool = 'WebSearch' | 'Writer';
interface Task {
  task_id: number;
  task: string;
  tool: Tool;
}
type TaskResult = string | WebSearchResult;

// Helper to convert file to base64
const toBase64 = (file: File): Promise<string> => new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.readAsDataURL(file);
    reader.onload = () => {
        if (typeof reader.result === 'string') {
            resolve(reader.result.split(',')[1]);
        } else {
            reject(new Error('Failed to read file as base64 string.'));
        }
    };
    reader.onerror = error => reject(error);
});


const AgentWorkspace: React.FC = () => {
  const [goal, setGoal] = useState<string>('');
  const [files, setFiles] = useState<File[]>([]);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [taskResults, setTaskResults] = useState<Record<number, TaskResult>>({});
  const [finalResult, setFinalResult] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [agentStatus, setAgentStatus] = useState<string | null>(null);

  const cleanJsonString = (jsonStr: string): string => {
    const fenceRegex = /```(?:json)?\s*\n?([\s\S]*?)\n?\s*```/;
    const match = jsonStr.match(fenceRegex);
    if (match && match[1]) {
        return match[1].trim();
    }
    const firstBracket = jsonStr.indexOf('[');
    const lastBracket = jsonStr.lastIndexOf(']');
    if (firstBracket !== -1 && lastBracket > firstBracket) {
        return jsonStr.substring(firstBracket, lastBracket + 1);
    }
    const firstBrace = jsonStr.indexOf('{');
    const lastBrace = jsonStr.lastIndexOf('}');
    if (firstBrace !== -1 && lastBrace > firstBrace) {
        return jsonStr.substring(firstBrace, lastBrace + 1);
    }
    return jsonStr.trim();
  }
  
  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFiles = e.target.files;
    if (selectedFiles) {
        setFiles(prev => [...prev, ...Array.from(selectedFiles)]);
        setError(null);
    }
     // Reset the input value to allow re-uploading the same file
    e.target.value = '';
  };

  const removeFile = (indexToRemove: number) => {
    setFiles(prev => prev.filter((_, index) => index !== indexToRemove));
  };

  const handleExecute = useCallback(async (e: React.FormEvent) => {
    e.preventDefault();
    if (!goal.trim()) {
      setError('Goal cannot be empty.');
      return;
    }
    setLoading(true);
    setError(null);
    setTasks([]);
    setTaskResults({});
    setFinalResult('');
    setAgentStatus('Thinking...');

    try {
      // Step 0: Prepare files if they exist
      let fileInputs: FileInput[] | null = null;
      if (files.length > 0) {
        setAgentStatus(`Processing ${files.length} uploaded file(s)...`);
        fileInputs = await Promise.all(
          files.map(async (file) => {
            const base64 = await toBase64(file);
            return { base64, mimeType: file.type };
          })
        );
      }

      // Step 1: Planning
      setAgentStatus("Formulating a plan...");
      const fileContextInfo = files.length > 0 
        ? `The user has uploaded ${files.length} files: ${files.map(f => `'${f.name}'`).join(', ')}. You MUST analyze these files as your first step(s).` 
        : '';
      const planningPrompt = `You are an autonomous AI agent. Your task is to break down the following user goal into a series of actionable steps. ${fileContextInfo} For each step, you must choose exactly one tool: 'WebSearch' or 'Writer'. 'WebSearch' is for finding current information. 'Writer' is for generating, summarizing, or rephrasing text based on the information you have (including uploaded files). The user's goal is: "${goal}". Respond with a JSON array of objects, where each object has a 'task_id', 'task', and 'tool' key.`;
      
      const planningConfig = fileInputs ? {} : { responseMimeType: "application/json" };

      const planJsonString = await generateText(planningPrompt, {
        config: planningConfig,
        files: fileInputs
      });
      
      const parsedPlan: Task[] = JSON.parse(cleanJsonString(planJsonString));
      setTasks(parsedPlan);

      // Step 2: Execution
      const results: Record<number, TaskResult> = {};
      for (const task of parsedPlan) {
        setAgentStatus(`Executing task ${task.task_id}: ${task.task}`);
        let result: TaskResult;
        if (task.tool === 'WebSearch') {
          result = await performWebSearch(task.task);
        } else { // Writer tool
          const context = Object.entries(results).map(([id, res]) => `Result from task ${id}: ${typeof res === 'string' ? res : res.text}`).join('\n\n');
          const writerPrompt = `Your current task is: "${task.task}". Use the following context from previous tasks to complete your current task.\n\nContext:\n${context || 'No previous context.'}`;
          
          const isFirstTask = Object.keys(results).length === 0;
          // Pass files only to the first writer task if it's the first task overall
          const filesForTask = isFirstTask ? fileInputs : null;
          
          result = await generateText(writerPrompt, { files: filesForTask });
        }
        results[task.task_id] = result;
        setTaskResults(prev => ({...prev, [task.task_id]: result}));
      }

      // Step 3: Summarization
      setAgentStatus("Compiling final report...");
      const context = Object.entries(results).map(([id, res]) => `Result from task ${id}: ${typeof res === 'string' ? res : res.text}`).join('\n\n');
      const finalPrompt = `You are an AI agent. You have completed a series of tasks to achieve a user's goal. Based on the user's goal and the results of your tasks, provide a comprehensive final answer. \n\nUser's Goal: "${goal}"\n\nTask Results:\n${context}`;
      const finalAnswer = await generateText(finalPrompt);
      setFinalResult(finalAnswer);

    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'An unknown error occurred.';
      setError(`An error occurred: ${errorMessage}. Please check the console.`);
      console.error(err);
    } finally {
      setLoading(false);
      setAgentStatus(null);
    }
  }, [goal, files]);
  
  const SearchIcon = () => <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2" viewBox="0 0 20 20" fill="currentColor"><path fillRule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clipRule="evenodd" /></svg>;
  const WriteIcon = () => <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2" viewBox="0 0 20 20" fill="currentColor"><path d="M13.586 3.586a2 2 0 112.828 2.828l-.793.793-2.828-2.828.793-.793zM11.379 5.793L3 14.172V17h2.828l8.38-8.379-2.83-2.828z" /></svg>;
  const UploadIcon = () => <svg className="w-8 h-8 mx-auto mb-4 text-gray-500" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 20 16"><path stroke="currentColor" strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 13h3a3 3 0 0 0 0-6h-.025A5.56 5.56 0 0 0 16 6.5 5.5 5.5 0 0 0 5.207 5.021C5.137 5.017 5.071 5 5 5a4 4 0 0 0 0 8h2.167M10 15V6m0 0L8 8m2-2 2 2"/></svg>;
  const FileIcon = () => <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 flex-shrink-0 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" /></svg>;
  
  return (
    <Card>
      <div className="p-6">
        <h2 className="text-2xl font-semibold text-white mb-4">Autonomous Agent Workspace</h2>
        <p className="text-gray-400 mb-6">Define a high-level goal, attach files, and the AI agent will create a plan, execute tasks, and generate a complete report.</p>
        
        <form onSubmit={handleExecute} className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">Attach Files (Optional)</label>
              <div className="mt-1 flex flex-col items-center justify-center p-4 border-2 border-gray-600 border-dashed rounded-md">
                {files.length > 0 ? (
                    <div className="w-full space-y-2">
                        {files.map((file, index) => (
                            <div key={index} className="flex items-center justify-between bg-gray-700/50 p-2 rounded-md">
                                <div className="flex items-center gap-2 overflow-hidden">
                                    <FileIcon />
                                    <span className="text-sm text-gray-300 truncate">{file.name}</span>
                                </div>
                                <button type="button" onClick={() => removeFile(index)} className="text-xs text-red-400 hover:text-red-500 font-bold" disabled={loading}>✕</button>
                            </div>
                        ))}
                         <label htmlFor="file-upload" className="text-center cursor-pointer w-full mt-2 block text-sm font-medium text-indigo-400 hover:text-indigo-500">
                             Add more files...
                         </label>
                    </div>
                ) : (
                  <label htmlFor="file-upload" className="space-y-1 text-center cursor-pointer w-full py-4">
                    <UploadIcon/>
                    <div className="flex text-sm text-gray-500 justify-center">
                      <span className="relative rounded-md font-medium text-indigo-400 hover:text-indigo-500">
                        <span>Upload files</span>
                      </span>
                      <p className="pl-1">or drag and drop</p>
                    </div>
                    <p className="text-xs text-gray-500">PDF, TXT, CSV, etc.</p>
                  </label>
                )}
                <input id="file-upload" name="file-upload" type="file" multiple className="sr-only" onChange={handleFileChange} disabled={loading}/>
              </div>
            </div>
            
            <div>
                <label htmlFor="goal" className="block text-sm font-medium text-gray-300 mb-2">Define Your Goal</label>
                <textarea
                    id="goal"
                    value={goal}
                    onChange={(e) => setGoal(e.target.value)}
                    placeholder="e.g., Summarize the attached documents and create a presentation outline."
                    className="w-full h-24 p-3 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-500 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition"
                    disabled={loading}
                />
            </div>
          
          <button
            type="submit"
            disabled={loading || !goal}
            className="w-full flex justify-center items-center gap-2 px-4 py-3 bg-indigo-600 text-white font-semibold rounded-md hover:bg-indigo-700 disabled:bg-gray-600 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? <><Spinner /> {agentStatus || 'Working...'}</> : 'Execute Goal'}
          </button>
        </form>

        {error && <div className="mt-6 p-4 bg-red-900/50 border border-red-700 text-red-300 rounded-md whitespace-pre-wrap">{error}</div>}

        <div className="mt-6 space-y-6">
          {tasks.length > 0 && tasks.map((task) => (
            <div key={task.task_id} className="bg-gray-800/70 p-4 rounded-lg border border-gray-700">
              <div className="flex items-center text-lg font-semibold text-indigo-300">
                {task.tool === 'WebSearch' ? <SearchIcon /> : <WriteIcon />}
                <span>Task {task.task_id}: {task.task}</span>
              </div>
              {taskResults[task.task_id] && (
                 <div className="mt-3 pl-7 border-l-2 border-gray-600 ml-2">
                    <h4 className="text-md font-semibold text-gray-300 mb-2">Result</h4>
                    <div className="p-3 bg-gray-900/50 rounded-md text-gray-300 whitespace-pre-wrap text-sm">
                      {typeof taskResults[task.task_id] === 'string' ? 
                        <p>{taskResults[task.task_id] as string}</p> : 
                        <>
                          <p>{(taskResults[task.task_id] as WebSearchResult).text}</p>
                          {(taskResults[task.task_id] as WebSearchResult).sources.length > 0 && (
                            <div className="mt-4">
                               <h5 className="text-xs font-semibold text-gray-400 uppercase">Sources</h5>
                               <ul className="mt-1 space-y-1">
                                  {(taskResults[task.task_id] as WebSearchResult).sources.map(source => (
                                      <li key={source.uri}>
                                          <a href={source.uri} target="_blank" rel="noopener noreferrer" className="text-xs text-blue-400 hover:underline truncate block">
                                              {source.title || source.uri}
                                          </a>
                                      </li>
                                  ))}
                               </ul>
                            </div>
                          )}
                        </>
                      }
                    </div>
                 </div>
              )}
            </div>
          ))}

          {finalResult && (
             <div className="mt-8">
                <h3 className="text-2xl font-semibold text-white mb-3 bg-gradient-to-r from-green-300 to-blue-400 text-transparent bg-clip-text">Final Report</h3>
                <div className="p-4 bg-gray-800 border border-gray-700 rounded-md whitespace-pre-wrap">
                    <p className="text-gray-200">{finalResult}</p>
                </div>
            </div>
          )}
        </div>
      </div>
    </Card>
  );
};

expo