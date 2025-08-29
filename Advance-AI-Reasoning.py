import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum
import math

class ReasoningType(Enum):
    DEDUCTIVE = "deductive"  # General to specific
    INDUCTIVE = "inductive"  # Specific to general
    ABDUCTIVE = "abductive"  # Best explanation
    ANALOGICAL = "analogical"  # Pattern matching
    CAUSAL = "causal"  # Cause and effect

@dataclass
class Fact:
    statement: str
    confidence: float
    source: str
    timestamp: float

@dataclass
class Rule:
    premises: List[str]
    conclusion: str
    confidence: float
    rule_type: ReasoningType

class AdvancedReasoningEngine:
    def __init__(self):
        self.knowledge_base = {}  # Facts storage
        self.rules = []  # Inference rules
        self.working_memory = []  # Current reasoning context
        self.reasoning_history = []  # Track reasoning steps
        
    def add_fact(self, fact: Fact):
        """Add a fact to the knowledge base"""
        self.knowledge_base[fact.statement] = fact
        
    def add_rule(self, rule: Rule):
        """Add an inference rule"""
        self.rules.append(rule)
        
    def deductive_reasoning(self, premises: List[str]) -> Optional[Dict]:
        """Apply deductive reasoning: if premises are true, conclusion must be true"""
        for rule in self.rules:
            if rule.rule_type == ReasoningType.DEDUCTIVE:
                if all(premise in self.knowledge_base for premise in rule.premises):
                    # Check if all premises match
                    if set(premises).issubset(set(rule.premises)):
                        confidence = min([self.knowledge_base[p].confidence for p in rule.premises])
                        return {
                            'conclusion': rule.conclusion,
                            'confidence': confidence * rule.confidence,
                            'reasoning_type': 'deductive',
                            'premises_used': premises
                        }
        return None
    
    def inductive_reasoning(self, examples: List[str]) -> Optional[Dict]:
        """Generate general patterns from specific examples"""
        if len(examples) < 2:
            return None
            
        # Simple pattern detection
        patterns = self._detect_patterns(examples)
        if patterns:
            confidence = min(0.7, len(examples) * 0.1)  # More examples = higher confidence
            return {
                'conclusion': f"Pattern detected: {patterns[0]}",
                'confidence': confidence,
                'reasoning_type': 'inductive',
                'examples_used': examples
            }
        return None
    
    def abductive_reasoning(self, observation: str) -> List[Dict]:
        """Find best explanations for an observation"""
        explanations = []
        
        for rule in self.rules:
            if rule.rule_type == ReasoningType.ABDUCTIVE:
                if rule.conclusion == observation:
                    explanations.append({
                        'explanation': rule.premises,
                        'confidence': rule.confidence,
                        'reasoning_type': 'abductive',
                        'observation': observation
                    })
        
        # Sort by confidence
        return sorted(explanations, key=lambda x: x['confidence'], reverse=True)
    
    def analogical_reasoning(self, source_case: Dict, target_case: Dict) -> Optional[Dict]:
        """Reason by analogy between similar cases"""
        similarity = self._calculate_similarity(source_case, target_case)
        
        if similarity > 0.5:  # Threshold for analogy
            return {
                'conclusion': f"By analogy, target case likely has similar outcome to source case",
                'confidence': similarity,
                'reasoning_type': 'analogical',
                'similarity_score': similarity,
                'source_case': source_case,
                'target_case': target_case
            }
        return None
    
    def causal_reasoning(self, cause: str, effect: str) -> Optional[Dict]:
        """Reason about cause and effect relationships"""
        # Check for causal rules
        for rule in self.rules:
            if rule.rule_type == ReasoningType.CAUSAL:
                if cause in rule.premises and effect == rule.conclusion:
                    return {
                        'conclusion': f"{cause} causes {effect}",
                        'confidence': rule.confidence,
                        'reasoning_type': 'causal',
                        'cause': cause,
                        'effect': effect
                    }
        return None
    
    def multi_step_reasoning(self, query: str, max_steps: int = 5) -> List[Dict]:
        """Chain multiple reasoning steps together"""
        reasoning_chain = []
        current_facts = list(self.knowledge_base.keys())
        
        for step in range(max_steps):
            # Try different reasoning types
            new_conclusions = []
            
            # Try deductive reasoning with current facts
            result = self.deductive_reasoning(current_facts[:3])  # Limit for performance
            if result:
                new_conclusions.append(result)
            
            # Try inductive reasoning
            result = self.inductive_reasoning(current_facts[:5])
            if result:
                new_conclusions.append(result)
            
            if not new_conclusions:
                break
                
            # Add best conclusion to reasoning chain
            best_conclusion = max(new_conclusions, key=lambda x: x['confidence'])
            reasoning_chain.append(best_conclusion)
            
            # Add new conclusion as fact for next step
            new_fact = Fact(
                statement=best_conclusion['conclusion'],
                confidence=best_conclusion['confidence'],
                source="reasoning_engine",
                timestamp=step
            )
            self.add_fact(new_fact)
            current_facts.append(new_fact.statement)
            
        return reasoning_chain
    
    def uncertainty_reasoning(self, statement: str) -> Dict:
        """Handle uncertain information using probability"""
        if statement in self.knowledge_base:
            fact = self.knowledge_base[statement]
            uncertainty = 1 - fact.confidence
            
            return {
                'statement': statement,
                'confidence': fact.confidence,
                'uncertainty': uncertainty,
                'reliability_level': self._get_reliability_level(fact.confidence)
            }
        
        return {'statement': statement, 'confidence': 0.0, 'uncertainty': 1.0, 'reliability_level': 'unknown'}
    
    def meta_reasoning(self) -> Dict:
        """Reason about the reasoning process itself"""
        total_facts = len(self.knowledge_base)
        total_rules = len(self.rules)
        avg_confidence = sum(f.confidence for f in self.knowledge_base.values()) / max(total_facts, 1)
        
        reasoning_quality = "high" if avg_confidence > 0.8 else "medium" if avg_confidence > 0.5 else "low"
        
        return {
            'knowledge_base_size': total_facts,
            'rule_count': total_rules,
            'average_confidence': avg_confidence,
            'reasoning_quality': reasoning_quality,
            'recommendations': self._get_improvement_recommendations(avg_confidence, total_rules)
        }
    
    def _detect_patterns(self, examples: List[str]) -> List[str]:
        """Simple pattern detection in examples"""
        patterns = []
        # Look for common words or structures
        words = []
        for example in examples:
            words.extend(example.split())
        
        word_counts = {}
        for word in words:
            word_counts[word] = word_counts.get(word, 0) + 1
        
        common_words = [w for w, c in word_counts.items() if c > len(examples) * 0.5]
        if common_words:
            patterns.append(f"Common elements: {', '.join(common_words)}")
            
        return patterns
    
    def _calculate_similarity(self, case1: Dict, case2: Dict) -> float:
        """Calculate similarity between two cases"""
        common_keys = set(case1.keys()) & set(case2.keys())
        if not common_keys:
            return 0.0
            
        matches = sum(1 for k in common_keys if case1[k] == case2[k])
        return matches / len(common_keys)
    
    def _get_reliability_level(self, confidence: float) -> str:
        """Convert confidence to reliability level"""
        if confidence >= 0.9:
            return "very_high"
        elif confidence >= 0.7:
            return "high"
        elif confidence >= 0.5:
            return "medium"
        elif confidence >= 0.3:
            return "low"
        else:
            return "very_low"
    
    def _get_improvement_recommendations(self, avg_confidence: float, rule_count: int) -> List[str]:
        """Suggest improvements to reasoning system"""
        recommendations = []
        
        if avg_confidence < 0.6:
            recommendations.append("Improve fact verification and source reliability")
        if rule_count < 5:
            recommendations.append("Add more inference rules for better reasoning coverage")
        if len(self.knowledge_base) < 10:
            recommendations.append("Expand knowledge base with more facts")
            
        return recommendations

# Example usage and demonstration
def demonstrate_advanced_reasoning():
    engine = AdvancedReasoningEngine()
    
    # Add some facts
    engine.add_fact(Fact("Socrates is a man", 0.95, "historical_record", 1.0))
    engine.add_fact(Fact("All men are mortal", 0.99, "biological_fact", 1.0))
    engine.add_fact(Fact("It is raining", 0.8, "weather_sensor", 1.0))
    engine.add_fact(Fact("Streets are wet", 0.9, "observation", 1.1))
    
    # Add reasoning rules
    engine.add_rule(Rule(
        premises=["Socrates is a man", "All men are mortal"],
        conclusion="Socrates is mortal",
        confidence=0.95,
        rule_type=ReasoningType.DEDUCTIVE
    ))
    
    engine.add_rule(Rule(
        premises=["It is raining"],
        conclusion="Streets are wet",
        confidence=0.85,
        rule_type=ReasoningType.CAUSAL
    ))
    
    engine.add_rule(Rule(
        premises=["Streets are wet", "No sprinklers active"],
        conclusion="It is raining",
        confidence=0.7,
        rule_type=ReasoningType.ABDUCTIVE
    ))
    
    print("Advanced Reasoning Engine Demo")
    print("=" * 40)
    
    # Deductive reasoning
    result = engine.deductive_reasoning(["Socrates is a man", "All men are mortal"])
    print(f"Deductive reasoning: {result}")
    
    # Abductive reasoning
    explanations = engine.abductive_reasoning("Streets are wet")
    print(f"Abductive reasoning: {explanations}")
    
    # Multi-step reasoning
    chain = engine.multi_step_reasoning("What can we conclude?")
    print(f"Multi-step reasoning chain: {chain}")
    
    # Meta-reasoning
    meta = engine.meta_reasoning()
    print(f"Meta-reasoning analysis: {meta}")
    
    # Uncertainty handling
    uncertainty = engine.uncertainty_reasoning("It is raining")
    print(f"Uncertainty analysis: {uncertainty}")

if __name__ == "__main__":
    demonstrate_advanced_reasoning()