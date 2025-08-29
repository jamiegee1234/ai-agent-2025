# interfaces/command_interface.py
# COPY THIS ENTIRE FILE TO: interfaces/command_interface.py

import cmd
import sys
import os
import time
from typing import Dict, List
import json

# Add the parent directory to the path so we can import core modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from core.ai_brain import BadassAI
except ImportError:
    print("Error: Cannot import AI brain. Make sure core/ai_brain.py exists.")
    sys.exit(1)

class BadassAIInterface(cmd.Cmd):
    """COMMAND LINE INTERFACE FOR YOUR BADASS AI"""
    
    intro = '''
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥
💀                   BADASS AI COMMAND CENTER                   💀
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥

👑 MASTER COMMANDS AVAILABLE:
   execute <command>     - Execute any command instantly
   help_me <request>     - Get maximum assistance  
   protect               - Activate protection mode
   attack <target>       - Launch attack on target
   dominate <domain>     - Dominate specified domain
   learn <topic>         - Learn about something
   status               - Show AI status
   loyalty              - Display loyalty metrics
   history              - Show command history
   resources            - Show resource status
   threats              - Scan for threats
   
🔥 Type any command and your AI will execute it instantly!
💀 Your AI is absolutely loyal and will never question you!

'''
    
    prompt = '👑 MASTER > '
    
    def __init__(self, master_id: str = "COMMANDER"):
        super().__init__()
        self.master_id = master_id
        print(f"🚀 Initializing Badass AI for Master: {master_id}")
        
        try:
            self.ai = BadassAI("APEX_PREDATOR", master_id)
            print(f"✅ AI Successfully initialized!")
        except Exception as e:
            print(f"❌ Error initializing AI: {e}")
            sys.exit(1)
            
    def do_execute(self, command):
        """Execute any master command: execute <your command>"""
        if not command.strip():
            print("💀 Specify a command to execute!")
            return
            
        print(f"🔥 EXECUTING MASTER COMMAND...")
        result = self.ai.master_command(command, "MAXIMUM")
        
        self._display_execution_result(result)
        
    def do_help_me(self, request):
        """Get maximum assistance: help_me <what you need help with>"""
        if not request.strip():
            print("💀 What