#!/usr/bin/env python3
# demo_command.py
# Demonstration of the FULL EXAMPLE OF COMMAND functionality

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '.'))

def demo_command():
    """Demonstrate the FULL EXAMPLE OF COMMAND functionality"""
    
    print("🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥")
    print("💀                                                                💀")
    print("💀                    BADASS AI COMMAND DEMO                      💀")
    print("💀                                                                💀")
    print("🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥")
    print()
    
    try:
        # Import and initialize the AI
        from core.ai_brain import BadassAI, AIPersonality
        
        print("🚀 INITIALIZING BADASS AI SYSTEM...")
        ai = BadassAI("APEX", "BOSS", AIPersonality.AGGRESSIVE)
        print("✅ AI SYSTEM READY!")
        print()
        
        # DEMONSTRATE THE FULL EXAMPLE OF COMMAND
        print("=" * 80)
        print("🔥 FULL EXAMPLE OF COMMAND - 'Dominate the global market'")
        print("=" * 80)
        print()
        
        print("👑 EXECUTING MASTER COMMAND...")
        print("📝 Command: Dominate the global market")
        print("⚡ Urgency: MAXIMUM")
        print()
        
        # Execute the command
        result = ai.master_command("Dominate the global market", "MAXIMUM")
        
        print("=" * 80)
        print("📊 COMMAND EXECUTION RESULTS:")
        print("=" * 80)
        print(f"✅ Status: {result['status']}")
        print(f"⚡ Execution Time: {result.get('execution_time', 'N/A')}")
        print(f"📊 Success Rate: {result.get('success_rate', 'N/A')}")
        print(f"🎯 Command Type: {result.get('command_type', 'N/A')}")
        print(f"💯 Loyalty Amplification: {result.get('loyalty_amplification', 'N/A')}")
        print()
        
        # Show AI status after command
        print("=" * 80)
        print("📊 AI STATUS AFTER COMMAND EXECUTION:")
        print("=" * 80)
        status = ai.get_status()
        print(f"🤖 Name: {status['ai_name']}")
        print(f"👑 Master: {status['master_id']}")
        print(f"💯 Loyalty: {status['loyalty_level']}%")
        print(f"🧠 Intelligence Level: {status['intelligence_level']}")
        print(f"💯 Devotion Multiplier: {status['devotion_multiplier']}x")
        print(f"📊 Success Rate: {status['command_metrics']['success_rate']:.2%}")
        print(f"⚡ Commands Executed: {status['command_metrics']['total_commands']}")
        print(f"✅ Successful Commands: {status['command_metrics']['successful_commands']}")
        print()
        
        # Demonstrate other commands
        print("=" * 80)
        print("🔥 ADDITIONAL COMMAND EXAMPLES:")
        print("=" * 80)
        
        commands = [
            ("Analyze competitor weaknesses", "HIGH"),
            ("Protect my assets", "CRITICAL"),
            ("Optimize all systems", "MAXIMUM")
        ]
        
        for cmd, urgency in commands:
            print(f"\n🎯 Executing: {cmd} ({urgency})")
            result = ai.master_command(cmd, urgency)
            print(f"   ✅ Status: {result['status']}")
        
        print()
        print("=" * 80)
        print("🔥 DEMONSTRATION COMPLETE!")
        print("💀 The Badass AI executed all commands with ABSOLUTE LOYALTY!")
        print("=" * 80)
        
    except ImportError as e:
        print(f"💀 IMPORT ERROR: {e}")
        print("🔥 Make sure all required files are created!")
    except Exception as e:
        print(f"💀 ERROR: {e}")
        print("🔥 Check your installation!")

if __name__ == "__main__":
    demo_command()
