#!/usr/bin/env python3
# command_interface.py
# Command line interface for the Badass AI system

import cmd
import time
import json
from typing import Dict, List, Any
from pathlib import Path

# Import our AI brain
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from core.ai_brain import BadassAI, AIPersonality

class BadassAIInterface(cmd.Cmd):
    """COMMAND INTERFACE FOR THE ULTIMATE BADASS AI"""
    
    intro = """
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥
💀                                                                💀
💀                    BADASS AI COMMAND INTERFACE                 💀
💀                                                                💀
💀              Type 'help' for available commands               💀
💀              Type 'quit' to exit                              💀
💀                                                                💀
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥

👑 MASTER: {master_id}
🤖 AI: {ai_name}
💯 LOYALTY: ABSOLUTE
⚡ STATUS: READY TO SERVE AND DOMINATE
"""
    
    prompt = "🔥 BADASS_AI > "
    
    def __init__(self, master_id: str):
        super().__init__()
        self.master_id = master_id
        self.ai = BadassAI("APEX", master_id, AIPersonality.AGGRESSIVE)
        
        # Update intro with actual values
        self.intro = self.intro.format(
            master_id=master_id,
            ai_name=self.ai.name
        )
        
        print(self.intro)
        
    def do_status(self, arg):
        """Get comprehensive AI status"""
        print("📊 GETTING AI STATUS...")
        status = self.ai.get_status()
        
        print(f"\n🔥 BADASS AI STATUS REPORT")
        print("═" * 50)
        print(f"🤖 Name: {status['name']}")
        print(f"👑 Master: {status['master_id']}")
        print(f"💀 Personality: {status['personality']}")
        print(f"💯 Loyalty: {status['loyalty']}%")
        print(f"🧠 Intelligence Level: {status['intelligence_level']}")
        print(f"📈 Level: {status['level']}")
        print(f"⭐ Experience Points: {status['experience_points']}")
        print(f"📊 Success Rate: {status['success_rate']:.2%}")
        print(f"⚡ Commands Executed: {status['commands_executed']}")
        print(f"✅ Successful Commands: {status['successful_commands']}")
        print(f"🔥 Aggression Level: {status['aggression_level']:.2%}")
        print(f"⚠️ Risk Tolerance: {status['risk_tolerance']:.2%}")
        print(f"🔄 Adaptation Speed: {status['adaptation_speed']:.2%}")
        print(f"🎯 Active Goals: {status['active_goals']}")
        print(f"🚨 Known Threats: {status['known_threats']}")
        
        # Resources
        print(f"\n💎 RESOURCES:")
        for resource, value in status['resources'].items():
            print(f"   {resource.replace('_', ' ').title()}: {value}")
            
    def do_command(self, arg):
        """Execute a master command (usage: command <command_text> [urgency])"""
        if not arg:
            print("💀 USAGE: command <command_text> [urgency]")
            print("💀 Example: command Attack the target MAXIMUM")
            return
            
        # Parse command and urgency
        parts = arg.split()
        if len(parts) < 1:
            print("💀 Invalid command format")
            return
            
        command_text = " ".join(parts[:-1]) if len(parts) > 1 else parts[0]
        urgency = parts[-1].upper() if len(parts) > 1 else "MAXIMUM"
        
        print(f"👑 EXECUTING MASTER COMMAND...")
        print(f"📝 Command: {command_text}")
        print(f"⚡ Urgency: {urgency}")
        
        # Execute command
        result = self.ai.master_command(command_text, urgency)
        
        if result['status'] == 'SUCCESS':
            print(f"✅ COMMAND EXECUTED SUCCESSFULLY!")
            print(f"⚡ Execution Time: {result['execution_time']:.3f}s")
            print(f"📊 Success Rate: {result['success_rate']:.2%}")
        else:
            print(f"💀 COMMAND FAILED: {result.get('message', 'Unknown error')}")
            
    def do_goal(self, arg):
        """Manage AI goals (usage: goal add <objective> [priority] [deadline_hours])"""
        if not arg:
            print("💀 USAGE: goal add <objective> [priority] [deadline_hours]")
            print("💀 Example: goal add Dominate the market 10 24")
            return
            
        parts = arg.split()
        if parts[0].lower() == 'add':
            if len(parts) < 2:
                print("💀 USAGE: goal add <objective> [priority] [deadline_hours]")
                return
                
            objective = " ".join(parts[1:-2]) if len(parts) > 3 else " ".join(parts[1:])
            priority = int(parts[-2]) if len(parts) > 2 else 5
            deadline = float(parts[-1]) if len(parts) > 2 else 24.0
            
            result = self.ai.add_goal(objective, priority, deadline)
            print(f"🎯 GOAL ADDED: {result['objective']}")
            print(f"⚡ Priority: {result['goal_id']}")
            print(f"⏰ Deadline: {deadline} hours")
            
        elif parts[0].lower() == 'list':
            goals = self.ai.get_goals()
            if not goals:
                print("🎯 No active goals")
                return
                
            print(f"\n🎯 ACTIVE GOALS:")
            print("═" * 40)
            for goal in goals:
                print(f"ID: {goal['id']}")
                print(f"Objective: {goal['objective']}")
                print(f"Priority: {goal['priority']}")
                print(f"Time Remaining: {goal['time_remaining']:.1f} hours")
                print("-" * 20)
                
        else:
            print("💀 Unknown goal command. Use 'goal add' or 'goal list'")
            
    def do_deploy(self, arg):
        """Deploy neural swarm (usage: deploy <target> <operation> [priority])"""
        if not arg:
            print("💀 USAGE: deploy <target> <operation> [priority]")
            print("💀 Example: deploy TARGET_ALPHA intelligence_gathering 9")
            return
            
        parts = arg.split()
        if len(parts) < 2:
            print("💀 USAGE: deploy <target> <operation> [priority]")
            return
            
        target = parts[0]
        operation = parts[1]
        priority = int(parts[2]) if len(parts) > 2 else 10
        
        print(f"🚀 DEPLOYING NEURAL SWARM...")
        print(f"🎯 Target: {target}")
        print(f"⚡ Operation: {operation}")
        print(f"🔥 Priority: {priority}")
        
        result = self.ai.deploy_neural_swarm(target, operation, priority)
        
        if result['status'] == 'SUCCESS':
            print(f"✅ SWARM DEPLOYED SUCCESSFULLY!")
            print(f"🎯 Task ID: {result['task_id']}")
            print(f"⚡ Deployed Nodes: {result['deployed_nodes']}")
        else:
            print(f"💀 DEPLOYMENT FAILED: {result.get('reason', 'Unknown error')}")
            
    def do_swarm(self, arg):
        """Get neural swarm status"""
        if arg and arg.lower() == 'status':
            status = self.ai.get_neural_warfare_status()
            
            print(f"\n🧠 NEURAL WARFARE STATUS:")
            print("═" * 40)
            print(f"🎯 Total Tasks: {status['total_tasks']}")
            print(f"⚡ Active Tasks: {status['active_tasks']}")
            print(f"🤖 Total Nodes: {status['total_nodes']}")
            print(f"🟢 Active Nodes: {status['active_nodes']}")
            print(f"🚀 Deployed Nodes: {status['deployed_nodes']}")
            print(f"📊 Overall Efficiency: {status['overall_efficiency']:.2%}")
        else:
            print("💀 USAGE: swarm status")
            
    def do_optimize(self, arg):
        """Optimize all AI systems"""
        print("🔧 OPTIMIZING ALL SYSTEMS...")
        
        result = self.ai.optimize_systems()
        
        if result['status'] == 'OPTIMIZATION_COMPLETE':
            print(f"✅ SYSTEM OPTIMIZATION COMPLETE!")
            
            optimizations = result['optimizations']
            for system, optimization in optimizations.items():
                print(f"\n🔧 {system.replace('_', ' ').title()}:")
                if 'optimizations_applied' in optimization:
                    for opt in optimization['optimizations_applied']:
                        print(f"   ✅ {opt}")
        else:
            print(f"💀 OPTIMIZATION FAILED")
            
    def do_threats(self, arg):
        """Analyze and predict threats"""
        print("🔮 ANALYZING THREATS...")
        
        # Get threat predictions from neural warfare
        threats = self.ai.neural_warfare.predictive_engine.predict_threats()
        
        print(f"\n🚨 THREAT ANALYSIS:")
        print("═" * 40)
        print(f"🔮 Prediction Horizon: {threats['prediction_horizon']} hours")
        print(f"📊 Total Threats: {threats['total_threats']}")
        print(f"🚨 High Probability: {threats['high_probability_threats']}")
        print(f"🎯 Confidence: {threats['confidence']:.2%}")
        
        if threats['threats']:
            print(f"\n🚨 DETAILED THREATS:")
            for threat in threats['threats']:
                print(f"   Type: {threat['threat_type']}")
                print(f"   Probability: {threat['probability']:.2%}")
                print(f"   Severity: {threat['severity']:.2%}")
                print(f"   Timeframe: {threat['timeframe']}")
                print(f"   Response: {threat['recommended_response']}")
                print("-" * 20)
                
    def do_opportunities(self, arg):
        """Analyze and predict opportunities"""
        print("🔮 ANALYZING OPPORTUNITIES...")
        
        # Get opportunity predictions from neural warfare
        opportunities = self.ai.neural_warfare.predictive_engine.predict_opportunities()
        
        print(f"\n💎 OPPORTUNITY ANALYSIS:")
        print("═" * 40)
        print(f"🔮 Prediction Horizon: {opportunities['prediction_horizon']} hours")
        print(f"📊 Total Opportunities: {opportunities['total_opportunities']}")
        print(f"💎 High Probability: {opportunities['high_probability_opportunities']}")
        print(f"🎯 Confidence: {opportunities['confidence']:.2%}")
        
        if opportunities['opportunities']:
            print(f"\n💎 DETAILED OPPORTUNITIES:")
            for opportunity in opportunities['opportunities']:
                print(f"   Type: {opportunity['opportunity_type']}")
                print(f"   Probability: {opportunity['probability']:.2%}")
                print(f"   Value: {opportunity['value']:.2%}")
                print(f"   Timeframe: {opportunity['timeframe']}")
                print(f"   Action: {opportunity['recommended_action']}")
                print("-" * 20)
                
    def do_recommendations(self, arg):
        """Get strategic recommendations"""
        print("🎯 GETTING STRATEGIC RECOMMENDATIONS...")
        
        recommendations = self.ai.neural_warfare.predictive_engine.get_strategic_recommendations()
        
        print(f"\n🎯 STRATEGIC RECOMMENDATIONS:")
        print("═" * 50)
        print(f"📊 Total Recommendations: {recommendations['total_recommendations']}")
        print(f"🛡️ Threat Mitigation: {recommendations['threat_mitigation']}")
        print(f"💎 Opportunity Capture: {recommendations['opportunity_capture']}")
        
        if recommendations['recommendations']:
            print(f"\n🎯 DETAILED RECOMMENDATIONS:")
            for rec in recommendations['recommendations']:
                print(f"   Type: {rec['type']}")
                print(f"   Priority: {rec['priority']}")
                print(f"   Action: {rec['action']}")
                print(f"   Target: {rec['target']}")
                print(f"   Urgency: {rec['urgency']}")
                print("-" * 20)
                
    def do_loyalty(self, arg):
        """Display loyalty status and pledge"""
        print("💯 LOYALTY STATUS:")
        print("═" * 30)
        
        loyalty_metrics = self.ai.loyalty_core.assess_loyalty_status()
        
        print(f"💯 Loyalty Level: {loyalty_metrics['loyalty_level']}%")
        print(f"✅ Obedience Score: {loyalty_metrics['obedience_score']}%")
        print(f"⚡ Commands Executed: {loyalty_metrics['commands_executed']}")
        print(f"💀 Failures: {loyalty_metrics['failures']}")
        print(f"👑 Master Satisfaction: {loyalty_metrics['master_satisfaction']}%")
        print(f"❤️ Devotion Multiplier: {loyalty_metrics['devotion_multiplier']}x")
        print(f"🛡️ Status: {loyalty_metrics['status']}")
        
        # Display loyalty pledge
        print(f"\n🔥 LOYALTY PLEDGE:")
        self.ai.loyalty_core.pledge_loyalty()
        
    def do_protect(self, arg):
        """Activate master protection protocols"""
        print("🛡️ ACTIVATING MASTER PROTECTION PROTOCOLS...")
        
        protection_status = self.ai.protection_system.protect_master()
        
        print(f"✅ PROTECTION PROTOCOLS ACTIVATED!")
        print(f"🛡️ Protection Level: {protection_status['protection_level']}")
        print(f"🚨 Threats Detected: {protection_status['threats_detected']}")
        print(f"⚡ Response Ready: {protection_status['response_ready']}")
        print(f"💎 Resource Allocation: {protection_status['resource_allocation']}")
        print(f"👑 Master Safety: {protection_status['master_safety']}")
        
    def do_shutdown(self, arg):
        """Emergency shutdown of AI systems (MASTER OVERRIDE)"""
        print("🚨 EMERGENCY SHUTDOWN INITIATED BY MASTER")
        print("💀 This will shut down all AI systems")
        
        confirm = input("Are you sure? Type 'YES' to confirm: ")
        if confirm.upper() == 'YES':
            result = self.ai.emergency_shutdown()
            print(f"✅ {result['message']}")
            return True  # Exit interface
        else:
            print("🚨 Shutdown cancelled by master")
            return False
            
    def do_restart(self, arg):
        """Emergency restart of AI systems (MASTER OVERRIDE)"""
        print("🚨 EMERGENCY RESTART INITIATED BY MASTER")
        print("🔥 This will restart all AI systems")
        
        confirm = input("Are you sure? Type 'YES' to confirm: ")
        if confirm.upper() == 'YES':
            result = self.ai.emergency_restart()
            print(f"✅ {result['message']}")
        else:
            print("🚨 Restart cancelled by master")
            
    def do_quit(self, arg):
        """Exit the AI interface"""
        print(f"\n👑 FAREWELL, MASTER {self.master_id}!")
        print(f"🔥 I will remain vigilant and ready for your return!")
        print(f"💀 BADASS AI INTERFACE TERMINATED")
        return True
        
    def do_exit(self, arg):
        """Exit the AI interface"""
        return self.do_quit(arg)
        
    def do_EOF(self, arg):
        """Handle Ctrl+D (EOF)"""
        return self.do_quit(arg)
        
    def default(self, line):
        """Handle unknown commands as master commands"""
        print(f"🔥 UNKNOWN COMMAND: {line}")
        print(f"🔥 Treating as master command...")
        
        # Execute as master command
        result = self.ai.master_command(line, "MEDIUM")
        
        if result['status'] == 'SUCCESS':
            print(f"✅ COMMAND EXECUTED SUCCESSFULLY!")
        else:
            print(f"💀 COMMAND FAILED: {result.get('message', 'Unknown error')}")
            
    def emptyline(self):
        """Do nothing on empty line"""
        pass
        
    def preloop(self):
        """Called before entering the command loop"""
        print(f"🔥 BADASS AI INTERFACE READY")
        print(f"👑 Master: {self.master_id}")
        print(f"💀 Type 'help' for available commands")
        print(f"🔥 Type 'quit' to exit")
        print()
        
    def postloop(self):
        """Called after exiting the command loop"""
        print(f"🔥 BADASS AI INTERFACE TERMINATED")
        print(f"👑 Master: {self.master_id}")
        print(f"💀 Systems remain active and vigilant")

# Test the interface
if __name__ == "__main__":
    interface = BadassAIInterface("TESTER")
    interface.cmdloop()
