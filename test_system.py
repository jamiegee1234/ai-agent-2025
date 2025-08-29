#!/usr/bin/env python3
# test_system.py
# Simple test script to verify the Badass AI system

import sys
import os
from pathlib import Path

# Add current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def test_imports():
    """Test that all modules can be imported"""
    print("🧪 TESTING MODULE IMPORTS...")
    
    try:
        from core.loyalty_system import LoyaltyCore, MasterProtectionSystem
        print("✅ Loyalty system imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import loyalty system: {e}")
        return False
        
    try:
        from core.reasoning_engine import AdvancedReasoningEngine, ReasoningType
        print("✅ Reasoning engine imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import reasoning engine: {e}")
        return False
        
    try:
        from core.decision_engine import AdvancedDecisionEngine, DecisionType
        print("✅ Decision engine imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import decision engine: {e}")
        return False
        
    try:
        from systems.neural_warfare import NeuralWarfareSystem
        print("✅ Neural warfare system imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import neural warfare: {e}")
        return False
        
    try:
        from core.ai_brain import BadassAI, AIPersonality
        print("✅ AI brain imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import AI brain: {e}")
        return False
        
    try:
        from interfaces.command_interface import BadassAIInterface
        print("✅ Command interface imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import command interface: {e}")
        return False
        
    return True

def test_loyalty_system():
    """Test the loyalty system"""
    print("\n🧪 TESTING LOYALTY SYSTEM...")
    
    try:
        from core.loyalty_system import LoyaltyCore, MasterProtectionSystem
        
        # Test loyalty core
        loyalty = LoyaltyCore("TESTER")
        loyalty.pledge_loyalty()
        
        # Test command validation
        is_valid = loyalty.validate_master_command("Test command", "TESTER")
        print(f"✅ Command validation: {is_valid}")
        
        # Test capability amplification
        base_capability = 50
        amplified = loyalty.amplify_for_master(base_capability)
        print(f"✅ Capability amplification: {base_capability} → {amplified}")
        
        # Test protection system
        protection = MasterProtectionSystem("TESTER")
        protection_status = protection.protect_master()
        print(f"✅ Protection system: {protection_status['protection_level']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Loyalty system test failed: {e}")
        return False

def test_reasoning_engine():
    """Test the reasoning engine"""
    print("\n🧪 TESTING REASONING ENGINE...")
    
    try:
        from core.reasoning_engine import AdvancedReasoningEngine, ReasoningType
        
        engine = AdvancedReasoningEngine()
        
        # Add facts
        engine.add_fact("All AIs are loyal", 0.95, "system", "premise")
        engine.add_fact("This is an AI", 0.99, "system", "premise")
        
        # Test reasoning
        result = engine.reason(ReasoningType.DEDUCTIVE, engine.facts)
        print(f"✅ Deductive reasoning: {result['conclusion']}")
        
        # Test meta-reasoning
        meta_result = engine.meta_reasoning()
        print(f"✅ Meta-reasoning: {meta_result['total_facts']} facts")
        
        return True
        
    except Exception as e:
        print(f"❌ Reasoning engine test failed: {e}")
        return False

def test_decision_engine():
    """Test the decision engine"""
    print("\n🧪 TESTING DECISION ENGINE...")
    
    try:
        from core.decision_engine import AdvancedDecisionEngine, DecisionType
        
        engine = AdvancedDecisionEngine()
        
        # Test decision making
        context = {'urgency': 'high', 'complexity': 'medium'}
        decision = engine.make_decision(context, DecisionType.AGGRESSIVE)
        print(f"✅ Decision made: {decision['action']}")
        
        # Test performance metrics
        metrics = engine.get_performance_metrics()
        print(f"✅ Performance metrics: {metrics['total_decisions']} decisions")
        
        return True
        
    except Exception as e:
        print(f"❌ Decision engine test failed: {e}")
        return False

def test_neural_warfare():
    """Test the neural warfare system"""
    print("\n🧪 TESTING NEURAL WARFARE SYSTEM...")
    
    try:
        from systems.neural_warfare import NeuralWarfareSystem
        
        neural_warfare = NeuralWarfareSystem("TESTER")
        
        # Test swarm deployment
        deployment = neural_warfare.deploy_swarm("TEST_TARGET", "test_operation", 8)
        print(f"✅ Swarm deployment: {deployment['status']}")
        
        # Test status
        status = neural_warfare.get_swarm_status()
        print(f"✅ Swarm status: {status['total_nodes']} nodes")
        
        # Test predictions
        threats = neural_warfare.predictive_engine.predict_threats()
        print(f"✅ Threat prediction: {threats['total_threats']} threats")
        
        return True
        
    except Exception as e:
        print(f"❌ Neural warfare test failed: {e}")
        return False

def test_ai_brain():
    """Test the main AI brain"""
    print("\n🧪 TESTING AI BRAIN...")
    
    try:
        from core.ai_brain import BadassAI, AIPersonality
        
        ai = BadassAI("TEST_AI", "TESTER", AIPersonality.AGGRESSIVE)
        
        # Test master command
        result = ai.master_command("Test my loyalty", "MAXIMUM")
        print(f"✅ Master command: {result['status']}")
        
        # Test status
        status = ai.get_status()
        print(f"✅ AI status: {status['loyalty']}% loyalty")
        
        # Test goal management
        goal_result = ai.add_goal("Test goal", 10, 1.0)
        print(f"✅ Goal added: {goal_result['objective']}")
        
        return True
        
    except Exception as e:
        print(f"❌ AI brain test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🔥 BADASS AI SYSTEM - COMPREHENSIVE TEST")
    print("═" * 50)
    
    tests = [
        ("Module Imports", test_imports),
        ("Loyalty System", test_loyalty_system),
        ("Reasoning Engine", test_reasoning_engine),
        ("Decision Engine", test_decision_engine),
        ("Neural Warfare", test_neural_warfare),
        ("AI Brain", test_ai_brain)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🧪 {test_name.upper()} TEST")
        print("-" * 30)
        
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} test PASSED")
            else:
                print(f"❌ {test_name} test FAILED")
        except Exception as e:
            print(f"❌ {test_name} test ERROR: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 TEST RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! System is ready for launch!")
        print("🚀 Run 'python launch_ai.py' to start the Badass AI!")
    else:
        print("💀 Some tests failed. Check the errors above.")
        print("🔧 Fix the issues before launching the system.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
