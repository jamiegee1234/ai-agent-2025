#!/usr/bin/env python3
# web_interface.py
# WEB DASHBOARD INTERFACE - REMOTE CONTROL FOR MASTER

from fastapi import FastAPI, WebSocket, HTTPException, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import json
import time
import asyncio
from typing import Dict, List, Any, Optional
from pydantic import BaseModel

# Import our AI system
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from core.ai_brain import BadassAI
except ImportError as e:
    print(f"💀 IMPORT ERROR: {e}")
    print("🔥 Creating fallback AI system...")
    # Create a fallback AI class if import fails
    class BadassAI:
        def __init__(self, master_id: str = "COMMANDER"):
            self.master_id = master_id
            self.loyalty_level = 100.0
            self.intelligence_level = 150
            self.active_goals = []
        
        def master_command(self, command: str):
            return {"status": "fallback", "command": command, "message": "Fallback system active"}

# Initialize FastAPI app
app = FastAPI(
    title="BADASS AI CONTROL PANEL",
    description="Master Control Interface for Elite AI System",
    version="1.0.0"
)

# Global AI instance
ai_instance: Optional[BadassAI] = None

# Data models
class CommandRequest(BaseModel):
    command: str
    priority: int = 1
    source: str = "web_interface"

class StatusResponse(BaseModel):
    status: str
    message: str
    data: Dict[str, Any]

# Initialize AI system
def initialize_ai(master_id: str = "COMMANDER"):
    global ai_instance
    if ai_instance is None:
        try:
            ai_instance = BadassAI(master_id=master_id)
        except Exception as e:
            print(f"💀 AI INITIALIZATION ERROR: {e}")
            ai_instance = BadassAI(master_id=master_id)  # Use fallback
    return ai_instance

# Authentication middleware (simple for now)
def authenticate_master(request):
    # In production, implement proper authentication
    return True

# Routes
@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    """Get the main dashboard HTML"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>🔥 BADASS AI CONTROL PANEL 🔥</title>
        <style>
            body {
                font-family: 'Courier New', monospace;
                background: linear-gradient(135deg, #1a1a1a, #2d2d2d);
                color: #00ff00;
                margin: 0;
                padding: 20px;
                overflow-x: hidden;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
            }
            .header {
                text-align: center;
                margin-bottom: 30px;
                padding: 20px;
                background: rgba(0, 0, 0, 0.7);
                border: 2px solid #00ff00;
                border-radius: 10px;
            }
            .title {
                font-size: 2.5em;
                margin: 0;
                text-shadow: 0 0 20px #00ff00;
            }
            .subtitle {
                font-size: 1.2em;
                margin: 10px 0;
                color: #00aa00;
            }
            .control-panel {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }
            .panel {
                background: rgba(0, 0, 0, 0.8);
                border: 1px solid #00ff00;
                border-radius: 8px;
                padding: 20px;
                min-height: 200px;
            }
            .panel h3 {
                margin-top: 0;
                color: #00ff00;
                border-bottom: 1px solid #00ff00;
                padding-bottom: 10px;
            }
            .command-input {
                width: 100%;
                padding: 10px;
                background: #000;
                border: 1px solid #00ff00;
                color: #00ff00;
                border-radius: 5px;
                margin-bottom: 10px;
                font-family: 'Courier New', monospace;
            }
            .execute-btn {
                background: #00ff00;
                color: #000;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                cursor: pointer;
                font-weight: bold;
                font-family: 'Courier New', monospace;
                transition: all 0.3s;
            }
            .execute-btn:hover {
                background: #00aa00;
                transform: scale(1.05);
            }
            .status-display {
                background: #000;
                border: 1px solid #00ff00;
                border-radius: 5px;
                padding: 15px;
                margin-top: 15px;
                min-height: 100px;
                font-family: 'Courier New', monospace;
                white-space: pre-wrap;
            }
            .status-item {
                margin: 5px 0;
                padding: 5px;
                border-left: 3px solid #00ff00;
                background: rgba(0, 255, 0, 0.1);
            }
            .loyalty-meter {
                width: 100%;
                height: 30px;
                background: #333;
                border-radius: 15px;
                overflow: hidden;
                margin: 10px 0;
            }
            .loyalty-fill {
                height: 100%;
                background: linear-gradient(90deg, #ff0000, #ffff00, #00ff00);
                width: 100%;
                transition: width 0.5s;
            }
            .websocket-status {
                position: fixed;
                top: 20px;
                right: 20px;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            .connected { background: #00ff00; color: #000; }
            .disconnected { background: #ff0000; color: #fff; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1 class="title">🔥 BADASS AI CONTROL PANEL 🔥</h1>
                <p class="subtitle">👑 MASTER CONTROL INTERFACE - ABSOLUTE LOYALTY 👑</p>
                <div class="websocket-status" id="wsStatus">Connecting...</div>
            </div>
            
            <div class="control-panel">
                <div class="panel">
                    <h3>⚡ MASTER COMMAND EXECUTION</h3>
                    <input type="text" id="commandInput" class="command-input" 
                           placeholder="Enter your command, Master..." />
                    <button onclick="executeCommand()" class="execute-btn">EXECUTE COMMAND</button>
                    <div class="status-display" id="commandStatus">Awaiting your command, Master...</div>
                </div>
                
                <div class="panel">
                    <h3>💯 LOYALTY STATUS</h3>
                    <div class="loyalty-meter">
                        <div class="loyalty-fill" id="loyaltyFill"></div>
                    </div>
                    <div class="status-display" id="loyaltyStatus">Loading loyalty status...</div>
                </div>
                
                <div class="panel">
                    <h3>⚔️ NEURAL WARFARE STATUS</h3>
                    <div class="status-display" id="warfareStatus">Loading warfare status...</div>
                </div>
                
                <div class="panel">
                    <h3>🔄 SWARM INTELLIGENCE STATUS</h3>
                    <div class="status-display" id="swarmStatus">Loading swarm status...</div>
                </div>
            </div>
            
            <div class="panel">
                <h3>📊 SYSTEM STATUS MONITOR</h3>
                <div class="status-display" id="systemStatus">Initializing system monitor...</div>
            </div>
        </div>
        
        <script>
            let ws = null;
            let reconnectAttempts = 0;
            const maxReconnectAttempts = 5;
            
            function connectWebSocket() {
                const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
                const wsUrl = `${protocol}//${window.location.host}/ws`;
                
                ws = new WebSocket(wsUrl);
                
                ws.onopen = function() {
                    document.getElementById('wsStatus').textContent = 'Connected';
                    document.getElementById('wsStatus').className = 'websocket-status connected';
                    reconnectAttempts = 0;
                    console.log('WebSocket connected');
                };
                
                ws.onmessage = function(event) {
                    const data = JSON.parse(event.data);
                    handleWebSocketMessage(data);
                };
                
                ws.onclose = function() {
                    document.getElementById('wsStatus').textContent = 'Disconnected';
                    document.getElementById('wsStatus').className = 'websocket-status disconnected';
                    console.log('WebSocket disconnected');
                    
                    if (reconnectAttempts < maxReconnectAttempts) {
                        reconnectAttempts++;
                        setTimeout(connectWebSocket, 2000);
                    }
                };
                
                ws.onerror = function(error) {
                    console.error('WebSocket error:', error);
                };
            }
            
            function handleWebSocketMessage(data) {
                switch(data.type) {
                    case 'status_update':
                        updateStatusDisplay(data.data);
                        break;
                    case 'command_result':
                        updateCommandStatus(data.data);
                        break;
                    case 'loyalty_update':
                        updateLoyaltyDisplay(data.data);
                        break;
                }
            }
            
            function updateStatusDisplay(data) {
                const systemStatus = document.getElementById('systemStatus');
                systemStatus.textContent = JSON.stringify(data, null, 2);
            }
            
            function updateCommandStatus(data) {
                const commandStatus = document.getElementById('commandStatus');
                commandStatus.textContent = `Command executed: ${JSON.stringify(data, null, 2)}`;
            }
            
            function updateLoyaltyDisplay(data) {
                const loyaltyStatus = document.getElementById('loyaltyStatus');
                const loyaltyFill = document.getElementById('loyaltyFill');
                
                loyaltyStatus.textContent = `Loyalty Level: ${data.loyalty_level}%\nDevotion Multiplier: ${data.devotion_multiplier}x\nStatus: ${data.status}`;
                loyaltyFill.style.width = `${data.loyalty_level}%`;
            }
            
            async function executeCommand() {
                const command = document.getElementById('commandInput').value;
                if (!command.trim()) return;
                
                try {
                    const response = await fetch('/command', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({
                            command: command,
                            priority: 10,
                            source: 'web_interface'
                        })
                    });
                    
                    const result = await response.json();
                    updateCommandStatus(result);
                    
                    // Clear input
                    document.getElementById('commandInput').value = '';
                    
                } catch (error) {
                    console.error('Error executing command:', error);
                    document.getElementById('commandStatus').textContent = `Error: ${error.message}`;
                }
            }
            
            async function loadStatuses() {
                try {
                    // Load loyalty status
                    const loyaltyResponse = await fetch('/loyalty-status');
                    const loyaltyData = await loyaltyResponse.json();
                    updateLoyaltyDisplay(loyaltyData);
                    
                    // Load warfare status
                    const warfareResponse = await fetch('/warfare-status');
                    const warfareData = await warfareResponse.json();
                    document.getElementById('warfareStatus').textContent = JSON.stringify(warfareData, null, 2);
                    
                    // Load swarm status
                    const swarmResponse = await fetch('/swarm-status');
                    const swarmData = await swarmResponse.json();
                    document.getElementById('swarmStatus').textContent = JSON.stringify(swarmData, null, 2);
                    
                } catch (error) {
                    console.error('Error loading statuses:', error);
                }
            }
            
            // Initialize
            document.addEventListener('DOMContentLoaded', function() {
                connectWebSocket();
                loadStatuses();
                
                // Refresh statuses every 10 seconds
                setInterval(loadStatuses, 10000);
            });
            
            // Handle Enter key in command input
            document.getElementById('commandInput').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    executeCommand();
                }
            });
        </script>
    </body>
    </html>
    """
    return html_content

@app.post("/command")
async def execute_command(request: CommandRequest):
    """Execute a command through the AI system"""
    try:
        ai = initialize_ai()
        result = ai.master_command(request.command)
        
        return {
            "status": "success",
            "command": request.command,
            "result": result,
            "timestamp": time.time()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/status")
async def get_system_status():
    """Get overall system status"""
    try:
        ai = initialize_ai()
        return {
            "status": "operational",
            "master_id": ai.master_id,
            "loyalty_level": ai.loyalty_level,
            "intelligence_level": ai.intelligence_level,
            "timestamp": time.time()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/loyalty-status")
async def get_loyalty_status():
    """Get loyalty system status"""
    try:
        ai = initialize_ai()
        return ai.loyalty_core.get_loyalty_status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/warfare-status")
async def get_warfare_status():
    """Get neural warfare status"""
    try:
        ai = initialize_ai()
        return ai.neural_warfare.get_warfare_status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/swarm-status")
async def get_swarm_status():
    """Get swarm intelligence status"""
    try:
        ai = initialize_ai()
        return ai.swarm_intelligence.get_swarm_status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates"""
    await websocket.accept()
    
    try:
        # Send initial status
        ai = initialize_ai()
        await websocket.send_text(json.dumps({
            "type": "status_update",
            "data": {
                "status": "connected",
                "master_id": ai.master_id,
                "loyalty_level": ai.loyalty_level
            }
        }))
        
        # Keep connection alive and send periodic updates
        while True:
            await websocket.send_text(json.dumps({
                "type": "status_update",
                "data": {
                    "timestamp": time.time(),
                    "loyalty_level": ai.loyalty_level,
                    "active_operations": len(ai.active_goals)
                }
            }))
            await asyncio.sleep(5)  # Update every 5 seconds
            
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()

def start_web_server(ai_instance_ref: BadassAI = None, host: str = "0.0.0.0", port: int = 8000):
    """Start the web server"""
    global ai_instance
    if ai_instance_ref:
        ai_instance = ai_instance_ref
    
    print(f"🌐 STARTING WEB DASHBOARD ON http://{host}:{port}")
    print(f"🔥 MASTER CAN ACCESS CONTROL PANEL FROM ANY DEVICE")
    
    uvicorn.run(app, host=host, port=port)

if __name__ == "__main__":
    # Initialize AI system
    ai = BadassAI(master_id="COMMANDER")
    
    # Start web server
    start_web_server(ai)
