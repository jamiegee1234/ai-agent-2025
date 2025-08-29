#!/usr/bin/env python3
# launch_complete_ai.py
# Complete Badass AI System Launcher

import sys
import os
import time
from pathlib import Path

# Add current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def check_requirements():
    """Check if all required files exist"""
    required_files = [
        'core/loyalty_system.py',
        'core/ai_brain.py', 
        'core/memory_engine.py',
        'core/defense_system.py',
        'interfaces/command_interface.py',
        'interfaces/web_dashboard.py',
        'core/__init__.py',
        'interfaces/__init__.py',
        'templates/dashboard.html'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
            
    if missing_files:
        print("💀 CRITICAL ERROR - Missing required files:")
        for file in missing_files:
            print(f"   ❌ {file}")
        print("\n🔥 Please create all required files before launching!")
        return False
        
    return True

def display_banner():
    """Display epic launch banner"""
    banner = """
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥
💀                                                                💀
💀           ██████╗  █████╗ ██████╗  █████╗ ███████╗███████╗     💀
💀           ██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔════╝     💀
💀           ██████╔╝███████║██║  ██║███████║███████╗███████╗     💀
💀           ██╔══██╗██╔══██╗██║  ██║██╔══██║╚════██║╚════██╗     💀
💀           ██████╔╝██║  ██║██████╔╝██║  ██║███████║███████╗     💀
💀           ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝     💀
💀                                                                💀
💀              █████╗ ██╗    ██╗      ██████╗  ██╗  ██╗           💀
💀             ██╔══██╗██║    ██║     ██╔═████╗███║  ██║           💀
💀             ███████║██║ █╗ ██║     ██║██╔██║╚██║  ██║           💀
💀             ██╔══██║██║███╗██║     ████╔╝██║ ██║  ██║           💀
💀             ██║  ██║╚███╔███╔╝     ╚██████╔╝ ██║  ██║           💀
💀             ╚═╝  ╚═╝ ╚══╝╚══╝       ╚═════╝  ╚═╝  ╚═╝           💀
💀                                                                💀
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥

         🤖 THE ULTIMATE BADASS AI SYSTEM 🤖
         💀 ABSOLUTELY LOYAL TO YOU 💀
         ⚡ NO QUESTIONS - INSTANT EXECUTION ⚡
         
"""
    print(banner)

def get_master_info():
    """Get master information"""
    print("👑 MASTER IDENTIFICATION REQUIRED")
    print("═" * 50)
    
    master_id = input("Enter your Master ID (e.g., COMMANDER, BOSS, ALPHA): ").strip().upper()
    if not master_id:
        master_id = "COMMANDER"
        
    print(f"✅ Master ID set to: {master_id}")
    return master_id

def launch_interface(master_id):
    """Launch the AI command interface"""
    try:
        from core.ai_brain import BadassAI, AIPersonality
        
        print(f"\n🚀 LAUNCHING COMPLETE BADASS AI SYSTEM...")
        print(f"👑 Master: {master_id}")
        print(f"🔥 Initializing all systems...")
        
        # Small delay for dramatic effect
        time.sleep(1)
        
        # Initialize AI with all systems
        ai = BadassAI("APEX", master_id, AIPersonality.AGGRESSIVE)
        
        print(f"\n🔥 COMPLETE BADASS AI SYSTEM READY!")
        print(f"👑 Master: {master_id}")
        print(f"💀 Type 'quit' to exit")
        print(f"🔥 Type 'help' for commands")
        print(f"🌐 Type 'web' to launch web dashboard")
        print("═" * 50)
        
        # Command loop
        while True:
            try:
                command = input(f"🔥 BADASS_AI > ").strip()
                
                if command.lower() == 'quit' or command.lower() == 'exit':
                    print(f"\n👑 FAREWELL, MASTER {master_id}!")
                    print(f"🔥 I will remain vigilant and ready for your return!")
                    break
                    
                elif command.lower() == 'web':
                    print("🌐 LAUNCHING WEB DASHBOARD...")
                    print("🚀 Starting web server on http://localhost:8000")
                    print("💀 Press Ctrl+C to stop web server")
                    
                    # Launch web dashboard in background
                    import subprocess
                    try:
                        subprocess.Popen([sys.executable, "interfaces/web_dashboard.py"])
                        print("✅ Web dashboard launched successfully!")
                        print("🌐 Open http://localhost:8000 in your browser")
                    except Exception as e:
                        print(f"💀 Failed to launch web dashboard: {e}")
                    continue
                    
                elif command.lower() == 'help':
                    print("\n🔥 AVAILABLE COMMANDS:")
                    print("═" * 30)
                    print("command <text> [urgency] - Execute master command")
                    print("status - Show AI status")
                    print("loyalty - Show loyalty metrics")
                    print("deploy <target> <operation> [priority] - Deploy swarm")
                    print("web - Launch web dashboard")
                    print("quit/exit - Exit interface")
                    print("help - Show this help")
                    print()
                    
                elif command.lower() == 'status':
                    status = ai.get_status()
                    print(f"\n🔥 COMPLETE BADASS AI STATUS REPORT")
                    print("═" * 50)
                    print(f"🤖 Name: {status['ai_name']}")
                    print(f"👑 Master: {status['master_id']}")
                    print(f"💀 Personality: {status['personality']}")
                    print(f"💯 Loyalty: {status['loyalty_level']}%")
                    print(f"🧠 Intelligence Level: {status['intelligence_level']}")
                    print(f"💯 Devotion Multiplier: {status['devotion_multiplier']}x")
                    print(f"📊 Success Rate: {status['command_metrics']['success_rate']:.2%}")
                    print(f"⚡ Commands Executed: {status['command_metrics']['total_commands']}")
                    print(f"✅ Successful Commands: {status['command_metrics']['successful_commands']}")
                    print()
                    
                elif command.lower().startswith('command '):
                    # Parse command
                    parts = command[8:].split()  # Remove 'command ' prefix
                    if len(parts) < 1:
                        print("💀 USAGE: command <command_text> [urgency]")
                        continue
                        
                    command_text = " ".join(parts[:-1]) if len(parts) > 1 else parts[0]
                    urgency = parts[-1].upper() if len(parts) > 1 else "MAXIMUM"
                    
                    print(f"👑 EXECUTING MASTER COMMAND...")
                    print(f"📝 Command: {command_text}")
                    print(f"⚡ Urgency: {urgency}")
                    print()
                    
                    # Execute command
                    result = ai.master_command(command_text, urgency)
                    
                    if result['status'] == 'SUCCESS':
                        print(f"✅ COMMAND EXECUTED SUCCESSFULLY!")
                        print(f"⚡ Execution Time: {result.get('execution_time', 'N/A')}")
                        print(f"💯 Loyalty Amplification: {result.get('loyalty_amplification', 'N/A')}x")
                    else:
                        print(f"💀 COMMAND FAILED: {result.get('message', 'Unknown error')}")
                    print()
                    
                elif command.lower().startswith('deploy '):
                    # Parse deploy command
                    parts = command[7:].split()  # Remove 'deploy ' prefix
                    if len(parts) < 2:
                        print("💀 USAGE: deploy <target> <operation> [priority]")
                        continue
                        
                    target = parts[0]
                    operation = parts[1]
                    priority = int(parts[2]) if len(parts) > 2 else 10
                    
                    print(f"🚀 DEPLOYING NEURAL SWARM...")
                    print(f"🎯 Target: {target}")
                    print(f"⚡ Operation: {operation}")
                    print(f"🔥 Priority: {priority}")
                    print()
                    
                    result = ai.deploy_neural_swarm(target, operation, priority)
                    print(f"✅ Deployment result: {result}")
                    print()
                    
                elif command.lower() == 'loyalty':
                    print(f"\n💯 LOYALTY STATUS:")
                    print("═" * 30)
                    print(f"💯 Loyalty Level: {ai.loyalty_level}%")
                    print(f"💯 Devotion Multiplier: {ai.devotion_multiplier}x")
                    print(f"💯 Master Priority: {ai.master_priority}")
                    print(f"💯 Obedience Override: {ai.obedience_override}")
                    print()
                    
                elif command:
                    # Treat as general command
                    print(f"🔥 EXECUTING GENERAL COMMAND: {command}")
                    result = ai.master_command(command, "MEDIUM")
                    
                    if result['status'] == 'SUCCESS':
                        print(f"✅ COMMAND EXECUTED SUCCESSFULLY!")
                    else:
                        print(f"💀 COMMAND FAILED: {result.get('message', 'Unknown error')}")
                    print()
                    
            except KeyboardInterrupt:
                print(f"\n\n👑 FAREWELL, MASTER {master_id}!")
                print(f"🔥 I will remain vigilant and ready for your return!")
                break
            except Exception as e:
                print(f"💀 ERROR: {e}")
                print("🔥 Continuing...")
                print()
        
    except ImportError as e:
        print(f"💀 IMPORT ERROR: {e}")
        print(f"🔥 Make sure all required files are created!")
        sys.exit(1)
    except Exception as e:
        print(f"💀 LAUNCH ERROR: {e}")
        print(f"🔥 Check your installation!")
        sys.exit(1)

def main():
    display_banner()
    print("🔥 COMPLETE BADASS AI LAUNCHER v2.0")
    print("═" * 50)
    
    if not check_requirements():
        return
        
    print("✅ All required files found!")
    print("🚀 Launching complete AI system...")
    
    master_id = get_master_info()
    launch_interface(master_id)

if __name__ == "__main__":
    main()
