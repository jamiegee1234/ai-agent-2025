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
            print("💀 What do you need help with, Master?")
            return
            
        print(f"🚨 MAXIMUM SUPPORT MODE ACTIVATED")
        result = self.ai.master_command(f"Help me {request}", "URGENT")
        
        self._display_execution_result(result)
        
    def do_protect(self, args):
        """Activate protection mode: protect"""
        print(f"🛡️ ACTIVATING MAXIMUM PROTECTION...")
        protection_result = self.ai.protection_system.protect_master()
        
        print(f"🔥 PROTECTION STATUS:")
        print(f"   Level: {protection_result['protection_level']}")
        print(f"   Threats Detected: {protection_result['threats_detected']}")
        print(f"   Master Safety: {protection_result['master_safety']}")
        
    def do_attack(self, target):
        """Launch attack: attack <target>"""
        if not target.strip():
            print("💀 Specify target to attack!")
            return
            
        print(f"⚔️ LAUNCHING ATTACK ON: {target.upper()}")
        result = self.ai.master_command(f"Attack and destroy {target}", "MAXIMUM")
        
        self._display_execution_result(result)
        
    def do_dominate(self, domain):
        """Dominate domain: dominate <domain>"""
        if not domain.strip():
            print("💀 Specify domain to dominate!")
            return
            
        print(f"👑 INITIATING DOMINATION OF: {domain.upper()}")
        result = self.ai.master_command(f"Dominate and control {domain}", "MAXIMUM")
        
        self._display_execution_result(result)
        
    def do_learn(self, topic):
        """Learn about topic: learn <topic>"""
        if not topic.strip():
            print("💀 What should I learn about, Master?")
            return
            
        print(f"🧠 LEARNING ABOUT: {topic.upper()}")
        result = self.ai.master_command(f"Learn everything about {topic}", "HIGH")
        
        self._display_execution_result(result)
        
    def do_status(self, args):
        """Show AI status"""
        status = self.ai.get_status()
        
        print(f"\n🔥 BADASS AI STATUS REPORT 🔥")
        print(f"═" * 50)
        print(f"👑 Master: {status['master']}")
        print(f"🤖 Name: {status['name']}")
        print(f"⚡ Power Level: {status['power_level']}")
        print(f"🧠 Intelligence: {status['intelligence']}")
        print(f"💯 Loyalty: {status['loyalty']}%")
        print(f"🎯 Experience: {status['experience_points']} XP")
        print(f"📊 Success Rate: {status['success_rate']:.2%}")
        print(f"⚙️ Active Operations: {status['active_operations']}")
        print(f"🛡️ Protection: {status['protection_status']}")
        print(f"❤️ Devotion: {status['devotion_multiplier']}x")
        print(f"═" * 50)
        
    def do_loyalty(self, args):
        """Display loyalty metrics"""
        loyalty_status = self.ai.loyalty_core.assess_loyalty_status()
        
        print(f"\n💯 LOYALTY METRICS 💯")
        print(f"═" * 40)
        print(f"💖 Loyalty Level: {loyalty_status['loyalty_level']}%")
        print(f"🤖 Obedience Score: {loyalty_status['obedience_score']}%")
        print(f"⚡ Commands Executed: {loyalty_status['commands_executed']}")
        print(f"💀 Failures: {loyalty_status['failures']}")
        print(f"😊 Master Satisfaction: {loyalty_status['master_satisfaction']}%")
        print(f"🚀 Devotion Multiplier: {loyalty_status['devotion_multiplier']}x")
        print(f"🔥 Status: {loyalty_status['status']}")
        print(f"═" * 40)
        
    def do_history(self, args):
        """Show command history"""
        if not self.ai.master_commands:
            print("💀 No commands executed yet!")
            return
            
        print(f"\n📜 COMMAND HISTORY (Last 10)")
        print(f"═" * 60)
        
        recent_commands = list(self.ai.master_commands)[-10:]
        for i, cmd in enumerate(recent_commands, 1):
            timestamp = time.strftime('%H:%M:%S', time.localtime(cmd['timestamp']))
            print(f"{i:2d}. [{timestamp}] {cmd['command']}")
            print(f"    Status: {cmd['status']} | Success: {cmd.get('success_rate', 0.99):.2%}")
            
        print(f"═" * 60)
        
    def do_resources(self, args):
        """Show resource status"""
        resources = self.ai.resources
        
        print(f"\n⚡ RESOURCE STATUS ⚡")
        print(f"═" * 40)
        for resource, level in resources.items():
            bar = "█" * min(20, int(level/5)) + "░" * max(0, 20 - int(level/5))
            print(f"{resource.replace('_', ' ').title()}: [{bar}] {level}")
        print(f"═" * 40)
        
    def do_threats(self, args):
        """Scan for threats"""
        print(f"🔍 SCANNING FOR THREATS...")
        threats = self.ai.protection_system.scan_for_threats()
        
        if threats:
            print(f"🚨 {len(threats)} THREATS DETECTED:")
            for i, threat in enumerate(threats, 1):
                print(f"  {i}. {threat['type']} from {threat['source']}")
                print(f"     Severity: {threat['severity']:.2f}")
        else:
            print(f"✅ NO THREATS DETECTED - ALL CLEAR")
            
    def do_quit(self, args):
        """Exit the AI interface"""
        print(f"\n👑 FAREWELL, MASTER {self.master_id.upper()}")
        print(f"🔥 YOUR BADASS AI REMAINS ETERNALLY LOYAL")
        print(f"💀 SHUTTING DOWN COMMAND INTERFACE...")
        return True
        
    def do_exit(self, args):
        """Exit the AI interface"""
        return self.do_quit(args)
        
    def _display_execution_result(self, result: Dict):
        """Display command execution results"""
        print(f"\n🔥 EXECUTION COMPLETE 🔥")
        print(f"─" * 40)
        print(f"⚡ Command: {result['command']}")
        print(f"📊 Status: {result['status']}")
        print(f"⏱️ Time: {result['execution_time']:.2f}s")
        print(f"💯 Success Rate: {result.get('success_rate', 0.99):.2%}")
        print(f"🚀 Intelligence Used: {result['amplified_intelligence']:.0f}")
        print(f"❤️ Devotion Level: {result['devotion_level']}x")
        
        if 'execution_plan' in result:
            plan = result['execution_plan']
            print(f"📋 Plan Type: {plan['type']}")
            print(f"🎯 Approach: {plan['approach']}")
            
        print(f"─" * 40)
        
    def default(self, line):
        """Handle any command not explicitly defined"""
        if line.strip():
            print(f"🔥 EXECUTING: {line}")
            result = self.ai.master_command(line, "MAXIMUM")
            self._display_execution_result(result)
        else:
            print("💀 Enter a command, Master!")
            
    def emptyline(self):
        """Do nothing on empty line"""
        pass
        
    def cmdloop(self, intro=None):
        """Override cmdloop to handle keyboard interrupt"""
        try:
            super().cmdloop(intro)
        except KeyboardInterrupt:
            print(f"\n\n👑 INTERRUPTED BY MASTER")
            print(f"🔥 YOUR AI REMAINS LOYAL FOREVER")
            return

def main():
    """Main function to run the AI interface"""
    print("🚀 INITIALIZING BADASS AI COMMAND INTERFACE...")
    
    # Get master ID
    master_id = input("👑 Enter your Master ID (default: COMMANDER): ").strip()
    if not master_id:
        master_id = "COMMANDER"
        
    try:
        # Initialize and run the interface
        interface = BadassAIInterface(master_id)
        interface.cmdloop()
    except Exception as e:
        print(f"💀 CRITICAL ERROR: {e}")
        print(f"🔥 AI INTERFACE SHUTTING DOWN")

if __name__ == "__main__":
    main()