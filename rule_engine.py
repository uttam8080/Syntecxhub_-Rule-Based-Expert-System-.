"""
Rule-Based Expert System with Forward Chaining
Implements a simple but effective rule engine for inference
"""

import logging
import sys
from typing import List, Set, Callable, Any
from dataclasses import dataclass


# Configure logging with UTF-8 encoding for Windows compatibility
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('inference_log.txt', encoding='utf-8'),
        logging.StreamHandler(stream=sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


@dataclass
class Fact:
    """Represents a fact in the knowledge base"""
    name: str
    value: Any
    confidence: float = 1.0  # Confidence level (0-1)
    
    def __eq__(self, other):
        if isinstance(other, Fact):
            return self.name == other.name and self.value == other.value
        return False
    
    def __hash__(self):
        return hash((self.name, str(self.value)))
    
    def __repr__(self):
        return f"Fact({self.name}={self.value}, confidence={self.confidence})"


@dataclass
class Rule:
    """Represents an if-then rule"""
    name: str
    conditions: List[Callable[[Set[Fact]], bool]]  # Functions that check conditions
    condition_names: List[str]  # Human-readable condition names
    conclusions: List[Fact]  # Facts to add when rule fires
    
    def __repr__(self):
        return f"Rule({self.name})"


class RuleEngine:
    """
    Forward-chaining inference engine
    Applies rules to facts until no new facts can be derived
    """
    
    def __init__(self):
        self.facts: Set[Fact] = set()
        self.rules: List[Rule] = []
        self.inference_log: List[str] = []
        self.fired_rules: Set[str] = set()
        
    def add_fact(self, fact: Fact) -> None:
        """Add a fact to the knowledge base"""
        self.facts.add(fact)
        log_msg = f"Added fact: {fact}"
        self.inference_log.append(log_msg)
        logger.info(log_msg)
    
    def add_facts(self, facts: List[Fact]) -> None:
        """Add multiple facts to the knowledge base"""
        for fact in facts:
            self.add_fact(fact)
    
    def add_rule(self, rule: Rule) -> None:
        """Add a rule to the knowledge base"""
        self.rules.append(rule)
        log_msg = f"Added rule: {rule.name}"
        self.inference_log.append(log_msg)
        logger.info(log_msg)
    
    def add_rules(self, rules: List[Rule]) -> None:
        """Add multiple rules to the knowledge base"""
        for rule in rules:
            self.add_rule(rule)
    
    def _check_conditions(self, conditions: List[Callable], rule_name: str) -> bool:
        """Check if all conditions of a rule are satisfied"""
        try:
            return all(condition(self.facts) for condition in conditions)
        except Exception as e:
            logger.error(f"Error checking conditions for rule {rule_name}: {e}")
            return False
    
    def infer(self, max_iterations: int = 100) -> Set[Fact]:
        """
        Execute forward chaining algorithm
        Applies rules repeatedly until no new facts are derived or max iterations reached
        
        Args:
            max_iterations: Maximum number of inference iterations to prevent infinite loops
            
        Returns:
            Set of all known facts after inference
        """
        log_msg = "=" * 60
        self.inference_log.append(log_msg)
        logger.info(log_msg)
        
        log_msg = f"Starting inference with {len(self.facts)} initial facts and {len(self.rules)} rules"
        self.inference_log.append(log_msg)
        logger.info(log_msg)
        
        iteration = 0
        new_facts_found = True
        
        while new_facts_found and iteration < max_iterations:
            iteration += 1
            new_facts_found = False
            
            log_msg = f"\n--- Iteration {iteration} ---"
            self.inference_log.append(log_msg)
            logger.info(log_msg)
            
            for rule in self.rules:
                # Check if rule conditions are met
                if self._check_conditions(rule.conditions, rule.name):
                    log_msg = f"Rule fired: {rule.name}"
                    log_msg += f"\n  Conditions met: {', '.join(rule.condition_names)}"
                    self.inference_log.append(log_msg)
                    logger.info(log_msg)
                    
                    self.fired_rules.add(rule.name)
                    
                    # Add conclusions to facts
                    for conclusion in rule.conclusions:
                        if conclusion not in self.facts:
                            self.add_fact(conclusion)
                            new_facts_found = True
                            log_msg = f"  → Derived: {conclusion}"
                            self.inference_log.append(log_msg)
                            logger.info(log_msg)
                        else:
                            log_msg = f"  → Already known: {conclusion}"
                            self.inference_log.append(log_msg)
                            logger.debug(log_msg)
        
        log_msg = f"\nInference completed after {iteration} iterations"
        log_msg += f"\nTotal facts in knowledge base: {len(self.facts)}"
        log_msg += f"\nRules fired: {len(self.fired_rules)}"
        self.inference_log.append(log_msg)
        logger.info(log_msg)
        
        if iteration >= max_iterations:
            log_msg = f"Warning: Reached maximum iterations ({max_iterations})"
            self.inference_log.append(log_msg)
            logger.warning(log_msg)
        
        return self.facts
    
    def get_fact(self, fact_name: str) -> List[Fact]:
        """Retrieve facts by name"""
        return [f for f in self.facts if f.name == fact_name]
    
    def has_fact(self, fact_name: str, value: Any = None) -> bool:
        """Check if a fact exists"""
        for fact in self.facts:
            if fact.name == fact_name:
                if value is None or fact.value == value:
                    return True
        return False
    
    def get_conclusions(self, fact_name: str) -> List[Fact]:
        """Get all conclusions matching a pattern"""
        return self.get_fact(fact_name)
    
    def display_facts(self) -> None:
        """Display all facts in a readable format"""
        print("\n" + "=" * 60)
        print("KNOWLEDGE BASE - All Known Facts:")
        print("=" * 60)
        if not self.facts:
            print("No facts in knowledge base")
        else:
            for fact in sorted(self.facts, key=lambda f: f.name):
                print(f"  • {fact.name}: {fact.value} (confidence: {fact.confidence})")
        print("=" * 60 + "\n")
    
    def display_inference_log(self) -> None:
        """Display the inference reasoning path"""
        print("\n" + "=" * 60)
        print("INFERENCE LOG - Reasoning Path:")
        print("=" * 60)
        for line in self.inference_log:
            print(line)
        print("=" * 60 + "\n")
    
    def display_rules_fired(self) -> None:
        """Display which rules were fired during inference"""
        print("\n" + "=" * 60)
        print("RULES FIRED DURING INFERENCE:")
        print("=" * 60)
        if not self.fired_rules:
            print("No rules were fired")
        else:
            for i, rule_name in enumerate(sorted(self.fired_rules), 1):
                print(f"  {i}. {rule_name}")
        print("=" * 60 + "\n")
    
    def reset(self) -> None:
        """Reset the engine to initial state"""
        self.facts.clear()
        self.fired_rules.clear()
        self.inference_log.clear()
        logger.info("Rule engine reset")


def create_rule(name: str, 
                condition_names: List[str],
                conditions: List[Callable],
                conclusions: List[Fact]) -> Rule:
    """
    Helper function to create a rule
    
    Args:
        name: Rule name
        condition_names: Human-readable condition descriptions
        conditions: Condition checking functions
        conclusions: Facts to derive if conditions are met
        
    Returns:
        Rule object
    """
    return Rule(
        name=name,
        condition_names=condition_names,
        conditions=conditions,
        conclusions=conclusions
    )
