#!/usr/bin/env python3
"""
AI Web Bridge - Connects the web interface to your REAL AI agent
This script allows the web commander to control your actual AI agent
"""

import sys
import os
import json
import time
from typing import Dict, Any

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from core.ai_brain import BadassAI
    from core.loyalty_system import LoyaltyCore
    print("Successfully imported AI core systems")
except ImportError as e:
    print(f"Import error: {e}")
    print("Make sure core/ai_brain.py and core/loyalty_system.py exist")
    sys.exit(1)

class AIWebBridge:
    """Bridge between web interface and your REAL AI agent"""
    
    def __init__(self):
        self.ai = None
        self.initialize_ai()
    
    def initialize_ai(self):
        """Initialize your REAL AI agent"""
        try:
            print("Initializing your REAL AI agent...")
            self.ai = BadassAI("APEX_PREDATOR", "WEB_COMMANDER")
            print("AI Agent initialized successfully!")
        except Exception as e:
            print(f"Failed to initialize AI: {e}")
            self.ai = None
    
    def execute_command(self, command: str, priority: str = "MAXIMUM") -> Dict[str, Any]:
        """Execute a command using your REAL AI agent"""
        if not self.ai:
            return {
                'status': 'ERROR',
                'message': 'AI Agent not initialized',
                'command': command
            }
        
        try:
            print(f"Executing command: {command}")
            print(f"Priority: {priority}")
            
            # Execute the command using your AI agent
            result = self.ai.master_command(command, priority)
            
            return {
                'status': 'SUCCESS',
                'command': command,
                'priority': priority,
                'result': result,
                'timestamp': time.time(),
                'executed_by': 'REAL_AI_AGENT'
            }
            
        except Exception as e:
            return {
                'status': 'ERROR',
                'command': command,
                'error': str(e),
                'timestamp': time.time()
            }
    
    def get_status(self) -> Dict[str, Any]:
        """Get current AI agent status"""
        if not self.ai:
            return {'status': 'OFFLINE', 'message': 'AI Agent not available'}
        
        try:
            return {
                'status': 'ONLINE',
                'name': self.ai.name,
                'intelligence': self.ai.intelligence_level,
                'loyalty': self.ai.loyalty_level,
                'resources': self.ai.resources,
                'master_id': self.ai.master_id,
                'timestamp': time.time()
            }
        except Exception as e:
            return {'status': 'ERROR', 'error': str(e)}

def main():
    """Main function for command-line execution"""
    if len(sys.argv) < 2:
        print("Usage: python ai_web_bridge.py <command> [priority]")
        print("Commands: execute, status, help")
        sys.exit(1)
    
    bridge = AIWebBridge()
    command = sys.argv[1]
    
    if command == "execute" and len(sys.argv) >= 3:
        # Execute a command
        cmd_text = " ".join(sys.argv[2:])
        priority = "MAXIMUM"
        result = bridge.execute_command(cmd_text, priority)
        print(json.dumps(result, indent=2))
        
    elif command == "status":
        # Get status
        status = bridge.get_status()
        print(json.dumps(status, indent=2))
        
    elif command == "help":
        print("""
AI Web Bridge - Your REAL AI Agent Interface

Available commands:
  execute <command>  - Execute any command with your AI agent
  status            - Get current AI agent status
  help              - Show this help message

Examples:
  python ai_web_bridge.py execute "optimize all systems"
  python ai_web_bridge.py execute "crush competition"
  python ai_web_bridge.py execute "eliminate threats"
  python ai_web_bridge.py status

Your AI agent will execute these commands with MAXIMUM priority!
        """)
        
    else:
        print(f"Unknown command: {command}")
        print("Use 'help' to see available commands")
        sys.exit(1)

if __name__ == "__main__":
    main()
