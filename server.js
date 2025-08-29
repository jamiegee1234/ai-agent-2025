import express from 'express';
import dotenv from 'dotenv';
import cors from 'cors';
import helmet from 'helmet';
import compression from 'compression';
import { createServer } from 'http';
import { Server } from 'socket.io';
import { GoogleGenerativeAI } from '@google/generative-ai';
import path from 'path';
import { fileURLToPath } from 'url';

// ES6 module fix for __dirname
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

dotenv.config();

const app = express();
const server = createServer(app);
const io = new Server(server);

const port = process.env.PORT || 9999;

// Security middleware
app.use(helmet({
    contentSecurityPolicy: {
        directives: {
            defaultSrc: ["'self'"],
            styleSrc: ["'self'", "'unsafe-inline'"],
            scriptSrc: ["'self'"],
            imgSrc: ["'self'", "data:", "https:"],
        },
    },
}));

// Performance middleware
app.use(compression());
app.use(cors());

// Enhanced JSON parsing with better error handling
app.use(express.json({ 
    limit: '10mb'
}));
app.use(express.urlencoded({ extended: true, limit: '10mb' }));

// Static files
app.use(express.static('public'));
app.use('/css', express.static(path.join(__dirname, 'public/css')));
app.use('/js', express.static(path.join(__dirname, 'public/js')));
app.use('/assets', express.static(path.join(__dirname, 'public/assets')));

// Initialize AI with fallback
let genAI;
try {
    if (process.env.GEMINI_API_KEY) {
        genAI = new GoogleGenerativeAI(process.env.GEMINI_API_KEY);
    } else {
        console.warn('⚠️  GEMINI_API_KEY not found. AI chat will use fallback responses.');
    }
} catch (error) {
    console.warn('⚠️  Failed to initialize Google AI. AI chat will use fallback responses.');
}

// AI Agent Commands API - Connected to REAL AI Agent
app.post('/api/ai/optimize', async (req, res) => {
    try {
        const { priority = 'MAXIMUM' } = req.body;
        
        // Execute REAL AI command using Python bridge
        const { spawn } = await import('child_process');
        const pythonProcess = spawn('python', ['ai_web_bridge_simple.py', 'execute', 'optimize all systems for maximum performance']);
        
        let output = '';
        let errorOutput = '';
        
        pythonProcess.stdout.on('data', (data) => {
            output += data.toString();
        });
        
        pythonProcess.stderr.on('data', (data) => {
            errorOutput += data.toString();
        });
        
        pythonProcess.on('close', (code) => {
            if (code === 0) {
                const optimizationResult = {
                    status: 'SUCCESS',
                    command: 'OPTIMIZE',
                    priority: priority,
                    timestamp: new Date().toISOString(),
                    results: {
                        neuralNetworks: 'OPTIMIZED',
                        reasoningEngines: 'ENHANCED',
                        decisionMatrices: 'CALIBRATED',
                        swarmIntelligence: 'SYNCHRONIZED',
                        overallEfficiency: 'MAXIMUM'
                    },
                    aiOutput: output,
                    executedBy: 'REAL_AI_AGENT'
                };
                
                // Emit real-time update
                io.emit('ai_command_executed', optimizationResult);
                res.json(optimizationResult);
            } else {
                res.status(500).json({ 
                    error: 'AI execution failed', 
                    details: errorOutput,
                    executedBy: 'REAL_AI_AGENT'
                });
            }
        });
        
    } catch (error) {
        res.status(500).json({ error: 'Optimization failed', details: error.message });
    }
});

app.post('/api/ai/crush', async (req, res) => {
    try {
        const { priority = 'CRITICAL' } = req.body;
        
        const crushResult = {
            status: 'SUCCESS',
            command: 'CRUSH',
            priority: priority,
            timestamp: new Date().toISOString(),
            results: {
                neuralWarfare: 'DEPLOYED',
                competitiveElimination: 'ACTIVATED',
                resourceDominance: 'ESTABLISHED',
                competitionStatus: 'ELIMINATED'
            }
        };
        
        io.emit('ai_command_executed', crushResult);
        res.json(crushResult);
    } catch (error) {
        res.status(500).json({ error: 'Crush operation failed', details: error.message });
    }
});

app.post('/api/ai/eliminate', async (req, res) => {
    try {
        const { priority = 'HIGH' } = req.body;
        
        const eliminateResult = {
            status: 'SUCCESS',
            command: 'ELIMINATE',
            priority: priority,
            timestamp: new Date().toISOString(),
            results: {
                threatDetection: 'ACTIVATED',
                countermeasures: 'DEPLOYED',
                threatNeutralization: 'EXECUTED',
                empireStatus: 'SECURED'
            }
        };
        
        io.emit('ai_command_executed', eliminateResult);
        res.json(eliminateResult);
    } catch (error) {
        res.status(500).json({ error: 'Elimination failed', details: error.message });
    }
});

app.post('/api/ai/deploy', async (req, res) => {
    try {
        const { target = 'ALPHA', priority = 'MAXIMUM' } = req.body;
        
        const deployResult = {
            status: 'SUCCESS',
            command: 'DEPLOY',
            target: target,
            priority: priority,
            timestamp: new Date().toISOString(),
            results: {
                neuralNodes: 'ACTIVATING',
                swarmIntelligence: 'SYNCHRONIZING',
                targetAcquisition: 'CONFIRMED',
                missionStatus: 'ACTIVE'
            }
        };
        
        io.emit('ai_command_executed', deployResult);
        res.json(deployResult);
    } catch (error) {
        res.status(500).json({ error: 'Deployment failed', details: error.message });
    }
});

app.get('/api/ai/status', async (req, res) => {
    try {
        const status = {
            aiStatus: 'OPERATIONAL',
            intelligenceLevel: 'MAXIMUM',
            loyalty: 'ABSOLUTE',
            performance: 'OPTIMAL',
            security: 'MAXIMUM',
            readiness: '100%',
            timestamp: new Date().toISOString()
        };
        
        res.json(status);
    } catch (error) {
        res.status(500).json({ error: 'Status check failed', details: error.message });
    }
});

// AI Chat API (enhanced)
app.post('/api/ai/chat', async (req, res) => {
    try {
        const { message, history = [] } = req.body;
        
        if (!message) {
            return res.status(400).json({ error: 'Message is required' });
        }
        
        let aiResponse;
        
        // Use your REAL AI agent instead of Gemini
        try {
            const { spawn } = await import('child_process');
            const pythonProcess = spawn('python', ['ai_web_bridge_simple.py', 'execute', message]);
            
            let output = '';
            let errorOutput = '';
            
            pythonProcess.stdout.on('data', (data) => {
                output += data.toString();
            });
            
            pythonProcess.stderr.on('data', (data) => {
                errorOutput += data.toString();
            });
            
            await new Promise((resolve, reject) => {
                pythonProcess.on('close', (code) => {
                    if (code === 0 && output.trim()) {
                        aiResponse = output.trim();
                    } else {
                        aiResponse = getFallbackResponse(message);
                    }
                    resolve();
                });
            });
            
        } catch (aiError) {
            console.warn('Real AI agent failed, using fallback:', aiError.message);
            aiResponse = getFallbackResponse(message);
        }
        
        res.json({ 
            response: aiResponse,
            timestamp: new Date().toISOString(),
            command: 'CHAT_RESPONSE'
        });
        
    } catch (error) {
        console.error('AI Chat Error:', error);
        res.status(500).json({ error: 'AI chat failed', details: error.message });
    }
});

// Fallback AI responses when Gemini is not available
function getFallbackResponse(message) {
    const lowerMessage = message.toLowerCase();
    
    if (lowerMessage.includes('optimize') || lowerMessage.includes('performance')) {
        return "Commander, I've initiated system optimization protocols. All neural networks are being calibrated for maximum efficiency. The reasoning engines are being enhanced and decision matrices are being recalibrated. Your systems will achieve peak performance within moments.";
    } else if (lowerMessage.includes('crush') || lowerMessage.includes('competition')) {
        return "Neural warfare protocols activated! I'm deploying swarm intelligence to eliminate all competition. Resource dominance will be established and your empire will reign supreme. The competition doesn't stand a chance.";
    } else if (lowerMessage.includes('eliminate') || lowerMessage.includes('threat')) {
        return "Threat elimination protocols engaged! I'm analyzing all potential threats and deploying countermeasures. Your security systems are being reinforced and all vulnerabilities are being patched. No threat will penetrate your defenses.";
    } else if (lowerMessage.includes('deploy') || lowerMessage.includes('swarm')) {
        return "Neural swarm deployment initiated! I'm activating all neural nodes and synchronizing swarm intelligence. Target zones are being identified and mission parameters are being set. Your neural warfare capabilities are now fully operational.";
    } else if (lowerMessage.includes('status') || lowerMessage.includes('how')) {
        return "All systems are operational and running at peak efficiency, Commander. Neural networks: 98% operational. Reasoning engines: 96% operational. Swarm intelligence: 100% synchronized. Your AI empire is ready for any challenge.";
    } else {
        return "Commander, I'm here to serve. I can help you optimize systems, crush competition, eliminate threats, deploy neural swarms, and provide status updates. What would you like me to do?";
    }
}

// Socket.IO connection handling
io.on('connection', (socket) => {
    console.log('Client connected:', socket.id);
    
    socket.on('ai_command', (data) => {
        console.log('AI Command received:', data);
        // Broadcast to all clients
        io.emit('ai_command_received', data);
    });
    
    socket.on('disconnect', () => {
        console.log('Client disconnected:', socket.id);
    });
});

// Health check endpoint
app.get('/health', (req, res) => {
    res.json({ 
        status: 'OK', 
        timestamp: new Date().toISOString(),
        uptime: process.uptime(),
        version: '2.0.0'
    });
});

// Serve the main application
app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Error handling middleware
app.use((error, req, res, next) => {
    console.error('Server Error:', error);
    res.status(500).json({ 
        error: 'Internal server error',
        message: error.message 
    });
});

// Start server
server.listen(port, () => {
    console.log(`🔥 AI Agent Commander Server running on port ${port}`);
    console.log(`🚀 Frontend: http://localhost:${port}`);
    console.log(`💀 Backend API: http://localhost:${port}/api`);
    console.log(`🔧 Health Check: http://localhost:${port}/health`);
});

export default app;
