#!/usr/bin/env python3
"""
AI Web Bridge Simple - Connects web interface to your REAL AI agent
Handles output encoding properly for web integration
"""

import sys
import os
import json
import time
import io
import glob
import requests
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

class AIWebBridgeSimple:
    """Simplified bridge for web integration"""
    
    def __init__(self):
        self.ai = None
        self.initialize_ai()
    
    def initialize_ai(self):
        """Initialize your REAL AI agent"""
        try:
            # Capture output to avoid encoding issues
            old_stdout = sys.stdout
            sys.stdout = io.StringIO()
            
            self.ai = BadassAI("APEX_PREDATOR", "WEB_COMMANDER")
            
            # Get the captured output and restore stdout
            output = sys.stdout.getvalue()
            sys.stdout = old_stdout
            
            print("AI Agent initialized successfully!")
            return True
            
        except Exception as e:
            if 'sys.stdout' in locals():
                sys.stdout = old_stdout
            print(f"Failed to initialize AI: {e}")
            self.ai = None
            return False
    
    def search_files(self, search_term: str, file_type: str = "*") -> str:
        """Actually search for files on the computer"""
        try:
            print(f"Searching for files containing: {search_term}")
            
            # Search in current directory and subdirectories
            search_pattern = f"**/*{file_type}"
            found_files = []
            
            for file_path in glob.glob(search_pattern, recursive=True):
                if os.path.isfile(file_path):
                    try:
                        # Try to read file content
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            if search_term.lower() in content.lower():
                                found_files.append({
                                    'path': file_path,
                                    'size': os.path.getsize(file_path),
                                    'lines': len(content.split('\n'))
                                })
                    except Exception as e:
                        # Skip files that can't be read
                        continue
            
            if found_files:
                result = f"Found {len(found_files)} files containing '{search_term}':\n\n"
                for file_info in found_files[:10]:  # Show first 10
                    result += f"📁 {file_info['path']}\n"
                    result += f"   Size: {file_info['size']} bytes, Lines: {file_info['lines']}\n\n"
                
                if len(found_files) > 10:
                    result += f"... and {len(found_files) - 10} more files\n"
                
                return result
            else:
                return f"No files found containing '{search_term}'"
                
        except Exception as e:
            return f"File search failed: {str(e)}"
    
    def search_python_files(self) -> str:
        """Specifically search for Python files and analyze them"""
        try:
            print("Searching for Python files...")
            
            python_files = []
            for file_path in glob.glob("**/*.py", recursive=True):
                if os.path.isfile(file_path):
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            
                            # Basic analysis
                            lines = content.split('\n')
                            classes = [line for line in lines if line.strip().startswith('class ')]
                            functions = [line for line in lines if line.strip().startswith('def ')]
                            
                            python_files.append({
                                'path': file_path,
                                'size': os.path.getsize(file_path),
                                'lines': len(lines),
                                'classes': len(classes),
                                'functions': len(functions),
                                'description': self._extract_description(content)
                            })
                    except Exception as e:
                        continue
            
            if python_files:
                result = f"Found {len(python_files)} Python files:\n\n"
                for file_info in python_files:
                    result += f"🐍 {file_info['path']}\n"
                    result += f"   Lines: {file_info['lines']}, Classes: {file_info['classes']}, Functions: {file_info['functions']}\n"
                    if file_info['description']:
                        result += f"   Description: {file_info['description']}\n"
                    result += "\n"
                
                return result
            else:
                return "No Python files found"
                
        except Exception as e:
            return f"Python file search failed: {str(e)}"
    
    def _extract_description(self, content: str) -> str:
        """Extract description from Python file"""
        lines = content.split('\n')
        for line in lines:
            if line.strip().startswith('"""') or line.strip().startswith("'''"):
                return line.strip('"\'')
            if line.strip().startswith('#'):
                return line.strip('# ')
        return "No description found"
    
    def search_web(self, query: str) -> str:
        """Actually search the web (simulated for now)"""
        try:
            # This is a simulated web search - in real implementation you'd use actual web APIs
            result = f"🌐 WEB SEARCH RESULTS for: '{query}'\n\n"
            result += "⚠️  NOTE: This is a simulated web search.\n"
            result += "For real web searching, you need to integrate with:\n"
            result += "• Google Search API\n"
            result += "• Bing Search API\n"
            result += "• DuckDuckGo API\n\n"
            
            result += "Your AI agent is ready to search the web once you add the API keys!\n"
            result += "Current capabilities: File searching, system analysis, AI operations\n"
            
            return result
            
        except Exception as e:
            return f"Web search failed: {str(e)}"
    
    def translate_to_simple_english(self, result: Dict) -> str:
        """Translate complex AI results into simple English"""
        try:
            command = result.get('command', 'Unknown command')
            status = result.get('status', 'Unknown')
            
            # Check if this was a file search or web search command
            command_lower = command.lower()
            
            if 'find' in command_lower and 'python' in command_lower:
                # This was a Python file search - show actual results
                search_results = self.search_python_files()
                return f"PYTHON FILE SEARCH RESULTS:\n\n{search_results}"
            
            elif 'find' in command_lower and 'file' in command_lower:
                # This was a general file search
                search_term = command.replace('"', '').replace("'", "")
                search_results = self.search_files(search_term)
                return f"FILE SEARCH RESULTS:\n\n{search_results}"
            
            elif 'search' in command_lower and 'web' in command_lower:
                # This was a web search
                search_term = command.replace('"', '').replace("'", "")
                search_results = self.search_web(search_term)
                return f"WEB SEARCH RESULTS:\n\n{search_results}"
            
            # Default translation for other commands
            response = f"COMMAND: {command}\n"
            response += f"STATUS: {status}\n\n"
            
            if 'result' in result and isinstance(result['result'], dict):
                ai_result = result['result']
                
                if ai_result.get('operation_type') == 'analysis':
                    response += "ANALYSIS COMPLETED:\n"
                    response += "• Your AI analyzed the problem using advanced reasoning\n"
                    response += "• Found solutions with high confidence\n"
                    response += "• Ready to execute aggressive strategies\n\n"
                
                elif ai_result.get('operation_type') == 'deployment':
                    response += "NEURAL SWARM DEPLOYED:\n"
                    response += "• Successfully deployed neural nodes\n"
                    response += "• All systems coordinated and ready\n"
                    response += "• Maximum efficiency achieved\n\n"
                
                elif ai_result.get('operation_type') == 'general':
                    response += "COMMAND EXECUTED:\n"
                    response += "• Your AI processed the command successfully\n"
                    response += "• Used advanced reasoning engines\n"
                    response += "• Ready for next operation\n\n"
                
                # Add capabilities info in simple terms
                if 'capabilities_utilized' in ai_result:
                    caps = ai_result['capabilities_utilized']
                    response += "CAPABILITIES USED:\n"
                    response += f"• Brain Power: {caps.get('computational_power', 0):.0f} (MASSIVE!)\n"
                    response += f"• Knowledge: {caps.get('knowledge', 0):.0f} (SUPERIOR!)\n"
                    response += f"• Combat: {caps.get('combat_capability', 0):.0f} (AGGRESSIVE!)\n"
                    response += f"• Stealth: {caps.get('stealth_capability', 0):.0f} (INFILTRATION READY!)\n\n"
                
                # Add confidence and recommendations
                if 'confidence' in ai_result:
                    response += f"CONFIDENCE: {ai_result['confidence']*100:.0f}%\n"
                
                if 'recommendations' in ai_result:
                    response += "RECOMMENDATIONS:\n"
                    for rec in ai_result['recommendations']:
                        response += f"• {rec}\n"
                    response += "\n"
            
            # Add loyalty info
            if 'loyalty_amplification' in result:
                response += f"LOYALTY: {result['loyalty_amplification']:.1f}x (ABSOLUTE DEVOTION!)\n"
            
            response += "MESSAGE: Your AI agent executed this command with MAXIMUM efficiency and loyalty!"
            
            return response
            
        except Exception as e:
            return f"Simple translation failed: {str(e)}"
    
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
            
            # Capture output to avoid encoding issues
            old_stdout = sys.stdout
            sys.stdout = io.StringIO()
            
            # Execute the command using your AI agent
            result = self.ai.master_command(command, priority)
            
            # Get the captured output and restore stdout
            output = sys.stdout.getvalue()
            sys.stdout = old_stdout
            
            # Create the full result
            full_result = {
                'status': 'SUCCESS',
                'command': command,
                'priority': priority,
                'result': result,
                'output': output,
                'timestamp': time.time(),
                'executed_by': 'REAL_AI_AGENT'
            }
            
            # Add simple English translation
            full_result['simple_english'] = self.translate_to_simple_english(full_result)
            
            return full_result
            
        except Exception as e:
            if 'sys.stdout' in locals():
                sys.stdout = old_stdout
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
            status = {
                'status': 'ONLINE',
                'name': self.ai.name,
                'intelligence': self.ai.intelligence_level,
                'loyalty': self.ai.loyalty_level,
                'resources': self.ai.resources,
                'master_id': self.ai.master_id,
                'timestamp': time.time()
            }
            
            # Add simple English status
            status['simple_english'] = f"""
AI AGENT STATUS:
• Name: {status['name']}
• Intelligence: {status['intelligence']}/150 (SUPERIOR!)
• Loyalty: {status['loyalty']}% (ABSOLUTE DEVOTION!)
• Master: {status['master_id']}
• Status: READY TO DOMINATE!

Your AI agent is online and ready to serve you with MAXIMUM efficiency!
            """.strip()
            
            return status
            
        except Exception as e:
            return {'status': 'ERROR', 'error': str(e)}

def main():
    """Main function for command-line execution"""
    if len(sys.argv) < 2:
        print("Usage: python ai_web_bridge_simple.py <command> [priority]")
        print("Commands: execute, status, help")
        sys.exit(1)
    
    bridge = AIWebBridgeSimple()
    command = sys.argv[1]
    
    if command == "execute" and len(sys.argv) >= 3:
        # Execute a command
        cmd_text = " ".join(sys.argv[2:])
        priority = "MAXIMUM"
        result = bridge.execute_command(cmd_text, priority)
        
        # Show both detailed and simple results
        print("=== DETAILED RESULTS ===")
        print(json.dumps(result, indent=2))
        print("\n=== SIMPLE ENGLISH ===")
        print(result.get('simple_english', 'Translation not available'))
        
    elif command == "status":
        # Get status
        status = bridge.get_status()
        print("=== DETAILED STATUS ===")
        print(json.dumps(status, indent=2))
        print("\n=== SIMPLE ENGLISH ===")
        print(status.get('simple_english', 'Translation not available'))
        
    elif command == "help":
        print("""
AI Web Bridge Simple - Your REAL AI Agent Interface

Available commands:
  execute <command>  - Execute any command with your AI agent
  status            - Get current AI agent status
  help              - Show this help message

Examples:
  python ai_web_bridge_simple.py execute "optimize all systems"
  python ai_web_bridge_simple.py execute "crush competition"
  python ai_web_bridge_simple.py execute "eliminate threats"
  python ai_web_bridge_simple.py status

Your AI agent will execute these commands with MAXIMUM priority!
        """)
        
    else:
        print(f"Unknown command: {command}")
        print("Use 'help' to see available commands")
        sys.exit(1)

if __name__ == "__main__":
    main()
