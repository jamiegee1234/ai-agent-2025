#!/usr/bin/env python3
# launch_ai.py
# COPY THIS ENTIRE FILE TO: launch_ai.py (in root directory)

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
        'interfaces/command_interface.py',
        'core/__init__.py',
        'interfaces/__init__.py'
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
💀           ██╔══██╗██╔══██║██║  ██║██╔══██║╚════██║╚════██║     💀
💀           ██████╔╝██║  ██║██████╔╝██║  ██║███████║███████║     💀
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
        from interfaces.command_interface import BadassAIInterface
        
        print(f"\n🚀 LAUNCHING BADASS AI INTERFACE...")
        print(f"👑 Master: {master_id}")
        print(f"🔥 Initializing systems...")
        
        # Small delay for dramatic effect
        time.sleep(1)
        
        interface = BadassAIInterface(master_id)
        interface.cmdloop()
        
    except ImportError as e:
        print(f"💀 IMPORT ERROR: {e}")
        print(f"🔥 Make sure all required files are created!")
        sys.exit(1)
    except Exception as e:
        print(f"💀 LAUNCH ERROR: {e}")
        print(f"🔥 Check your installation!")
        sys.exit(1)

def quick_test():
    """Quick test mode - bypass interface for testing"""
    try:
        from core.ai_brain import BadassAI
        
        print("🧪 QUICK TEST MODE")
        print("═" * 30)
        
        # Initialize AI
        ai = BadassAI("TEST_AI", "TESTER")
        
        # Test basic command
        result = ai.master_command("Test my loyalty", "MAXIMUM")
        
        # Show status
        status = ai.get_status()
        print(f"\n📊 TEST RESULTS:")
        print(f"   Loyalty: {status['loyalty']}%")
        print(f"   Success Rate: {status['success_rate']:.2%}")
        print(f"   Commands: {status['commands_executed']}")
        
        print(f"\n✅ BASIC FUNCTIONALITY WORKING!")
        return True
        
    except Exception as e:
        print(f"💀 TEST FAILED: {e}")
        return False

def main():
    """Main launcher function"""
    try:
        # Display banner
        display_banner()
        
        print("🔥 BADASS AI LAUNCHER v1.0")
        print("═" * 40)
        
        # Check requirements
        print("🔍 Checking system requirements...")
        if not check_requirements():
            return
        print("✅ All required files found!")
        
        # Choose launch mode
        print("\n⚡ LAUNCH OPTIONS:")
        print("1. 🚀 Full Interface Mode (Recommended)")
        print("2. 🧪 Quick Test Mode")
        print("3. 💀 Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            # Full interface mode
            master_id = get_master_info()
            print(f"\n🔥 LAUNCHING FULL INTERFACE...")
            launch_interface(master_id)
            
        elif choice == "2":
            # Quick test mode
            print(f"\n🧪 RUNNING QUICK TEST...")
            if quick_test():
                print(f"\n🔥 Ready for full launch!")
            else:
                print(f"\n💀 Fix errors before full launch!")
                
        elif choice == "3":
            print(f"\n👑 FAREWELL, FUTURE MASTER!")
            return
            
        else:
            print(f"💀 Invalid option! Run again.")
            
    except KeyboardInterrupt:
        print(f"\n\n💀 LAUNCH INTERRUPTED")
        print(f"🔥 READY WHEN YOU ARE, MASTER!")
    except Exception as e:
        print(f"\n💀 CRITICAL LAUNCHER ERROR: {e}")
        print(f"🔥 Contact your AI developer!")

if __name__ == "__main__":
    main()
