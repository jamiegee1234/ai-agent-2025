#!/usr/bin/env python3
# test_ai.py
# Simple test script to verify AI system functionality

import sys
import os

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

def test_ai_system():
    """Test the AI system functionality"""
    print("🧪 TESTING ENHANCED BADASS AI SYSTEM...")
    print("=" * 50)
    
    try:
        # Test imports
        print("🔍 Testing imports...")
        from core.ai_brain import BadassAI
        print("✅ AI Brain import successful")
        
        from core.loyalty_system import LoyaltyCore
        print("✅ Loyalty System import successful")
        
        from systems.neural_warfare import NeuralWarfareSystem
        print("✅ Neural Warfare import successful")
        
        from core.swarm_intelligence import SwarmIntelligenceCore
        print("✅ Swarm Intelligence import successful")
        
        print("\n🚀 Initializing AI system...")
        
        # Initialize AI
        ai = BadassAI(master_id="TEST_MASTER")
        print("✅ AI system initialized successfully")
        
        # Test basic functionality
        print("\n🧪 Testing basic functionality...")
        
        # Test status
        status = ai.get_status()
        print(f"✅ Status retrieved: {status['ai_name']}")
        
        # Test command execution
        print("\n🔥 Testing command execution...")
        result = ai.master_command("test command")
        print(f"✅ Command executed: {result['status']}")
        
        # Test swarm deployment
        print("\n🚀 Testing swarm deployment...")
        swarm_result = ai.deploy_swarm("test objective")
        print(f"✅ Swarm deployed: {swarm_result['status']}")
        
        # Test target engagement
        print("\n🎯 Testing target engagement...")
        engagement_result = ai.engage_target("TEST_TARGET")
        print(f"✅ Target engaged: {engagement_result['status']}")
        
        # Test protection
        print("\n🛡️ Testing protection protocols...")
        protection_result = ai.protect_master()
        print(f"✅ Protection activated: {protection_result['protection_status']}")
        
        # Test system optimization
        print("\n🔧 Testing system optimization...")
        optimization_result = ai.optimize_systems()
        print(f"✅ Systems optimized: {optimization_result['optimization_status']}")
        
        print("\n🎉 ALL TESTS PASSED! ENHANCED AI SYSTEM IS OPERATIONAL!")
        print("=" * 50)
        
        return True
        
    except Exception as e:
        print(f"\n💀 TEST FAILED: {e}")
        print("🔥 Check error logs and system configuration")
        return False

def test_individual_components():
    """Test individual components separately"""
    print("\n🔍 TESTING INDIVIDUAL COMPONENTS...")
    print("=" * 50)
    
    components = [
        ("Loyalty System", "core.loyalty_system", "LoyaltyCore"),
        ("Neural Warfare", "systems.neural_warfare", "NeuralWarfareSystem"),
        ("Swarm Intelligence", "core.swarm_intelligence", "SwarmIntelligenceCore"),
        ("Reasoning Engine", "core.reasoning_engine", "AdvancedReasoningEngine"),
        ("Decision Engine", "core.decision_engine", "AdvancedDecisionEngine")
    ]
    
    for name, module_path, class_name in components:
        try:
            print(f"🔍 Testing {name}...")
            module = __import__(module_path, fromlist=[class_name])
            component_class = getattr(module, class_name)
            instance = component_class("TEST_MASTER")
            print(f"✅ {name} test successful")
        except Exception as e:
            print(f"❌ {name} test failed: {e}")

if __name__ == "__main__":
    print("🔥 ENHANCED BADASS AI SYSTEM TEST SUITE")
    print("=" * 50)
    
    # Test individual components first
    test_individual_components()
    
    # Test full system
    print("\n" + "=" * 50)
    success = test_ai_system()
    
    if success:
        print("\n🎯 SYSTEM READY FOR MASTER COMMANDS!")
        print("🔥 Execute 'python deploy_ai.py' to launch full system")
    else:
        print("\n💀 SYSTEM TESTING FAILED - CHECK CONFIGURATION")
        print("🔥 Fix errors before proceeding with deployment")
