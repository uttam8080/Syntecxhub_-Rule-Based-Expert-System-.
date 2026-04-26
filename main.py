"""
Interactive Rule-Based Expert System
User interface for adding facts and running inference
"""

from rule_engine import RuleEngine, Fact, create_rule


def create_automotive_diagnostic_system():
    """
    Create an automotive diagnostic expert system
    Infers car problems based on symptoms
    """
    engine = RuleEngine()
    
    # Rule 1: Engine won't start + No battery light → Dead Battery
    rule1 = create_rule(
        name="Dead Battery Detection",
        condition_names=[
            "engine won't start",
            "no cranking sound"
        ],
        conditions=[
            lambda facts: engine.has_fact("symptom", "wont_start"),
            lambda facts: engine.has_fact("symptom", "no_crank_sound")
        ],
        conclusions=[
            Fact("problem", "dead_battery", confidence=0.85),
            Fact("action", "check_battery_voltage"),
            Fact("action", "test_battery_load")
        ]
    )
    
    # Rule 2: Engine starts + Rough idle + Check engine light → Engine Problem
    rule2 = create_rule(
        name="Engine Malfunction Detection",
        condition_names=[
            "engine starts",
            "rough idle",
            "check engine light on"
        ],
        conditions=[
            lambda facts: engine.has_fact("condition", "engine_starts"),
            lambda facts: engine.has_fact("symptom", "rough_idle"),
            lambda facts: engine.has_fact("warning", "check_engine_light")
        ],
        conclusions=[
            Fact("problem", "engine_malfunction", confidence=0.75),
            Fact("action", "read_error_codes"),
            Fact("action", "inspect_spark_plugs")
        ]
    )
    
    # Rule 3: Brakes feel soft + Brake warning light → Brake System Issue
    rule3 = create_rule(
        name="Brake System Diagnosis",
        condition_names=[
            "soft brake pedal",
            "brake warning light on"
        ],
        conditions=[
            lambda facts: engine.has_fact("symptom", "soft_brake_pedal"),
            lambda facts: engine.has_fact("warning", "brake_light_on")
        ],
        conclusions=[
            Fact("problem", "brake_system_issue", confidence=0.8),
            Fact("severity", "high"),
            Fact("action", "check_brake_fluid"),
            Fact("action", "inspect_brake_pads")
        ]
    )
    
    # Rule 4: Dead battery + Severe problem → High urgency
    rule4 = create_rule(
        name="Battery and Engine Issue Correlation",
        condition_names=[
            "dead battery diagnosed",
            "additional engine problem"
        ],
        conditions=[
            lambda facts: engine.has_fact("problem", "dead_battery"),
            lambda facts: engine.has_fact("problem", "engine_malfunction")
        ],
        conclusions=[
            Fact("finding", "might_be_alternator_issue", confidence=0.6),
            Fact("action", "test_alternator")
        ]
    )
    
    # Rule 5: High severity problem → Recommend mechanic visit
    rule5 = create_rule(
        name="Urgency Assessment",
        condition_names=[
            "severity is high",
            "any problem detected"
        ],
        conditions=[
            lambda facts: engine.has_fact("severity", "high"),
            lambda facts: any(f.name == "problem" for f in engine.facts)
        ],
        conclusions=[
            Fact("recommendation", "visit_mechanic_soon", confidence=0.95),
            Fact("recommendation", "do_not_drive_long_distances")
        ]
    )
    
    engine.add_rules([rule1, rule2, rule3, rule4, rule5])
    return engine


def display_menu():
    """Display the main menu"""
    print("\n" + "="*70)
    print("INTERACTIVE RULE-BASED EXPERT SYSTEM")
    print("="*70)
    print("1. Add a symptom/condition")
    print("2. View current facts")
    print("3. Run inference")
    print("4. View inference log")
    print("5. View problems diagnosed")
    print("6. View recommended actions")
    print("7. Reset knowledge base")
    print("8. Example scenario")
    print("9. Exit")
    print("="*70)


def add_fact_interactive(engine):
    """Interactively add a fact to the knowledge base"""
    print("\n--- Add New Fact ---")
    fact_type = input("Enter fact type (symptom/condition/warning): ").strip().lower()
    
    if fact_type not in ["symptom", "condition", "warning"]:
        print("Invalid fact type!")
        return
    
    fact_value = input(f"Enter {fact_type} name: ").strip()
    confidence_str = input("Confidence level (0-1) [default: 0.9]: ").strip()
    
    try:
        confidence = float(confidence_str) if confidence_str else 0.9
        confidence = max(0, min(1, confidence))  # Clamp between 0 and 1
    except ValueError:
        confidence = 0.9
    
    fact = Fact(fact_type, fact_value, confidence)
    engine.add_fact(fact)
    print(f"✓ Added: {fact}")


def run_interactive():
    """Run the interactive expert system"""
    print("\n" + "="*70)
    print("AUTOMOTIVE DIAGNOSTIC EXPERT SYSTEM")
    print("="*70)
    print("This system helps diagnose common car problems based on symptoms.")
    
    engine = create_automotive_diagnostic_system()
    print(f"[+] System initialized with {len(engine.rules)} diagnostic rules")
    
    while True:
        display_menu()
        choice = input("Select an option (1-9): ").strip()
        
        if choice == "1":
            add_fact_interactive(engine)
        
        elif choice == "2":
            engine.display_facts()
        
        elif choice == "3":
            print("\n[*] Running inference engine...")
            engine.infer()
            print("[+] Inference complete!")
        
        elif choice == "4":
            engine.display_inference_log()
        
        elif choice == "5":
            problems = engine.get_conclusions("problem")
            if not problems:
                print("\n[!] No problems diagnosed yet. Run inference first!")
            else:
                print("\n" + "="*70)
                print("DIAGNOSED PROBLEMS:")
                print("="*70)
                for problem in sorted(set(p.value for p in problems)):
                    confidence = next(p.confidence for p in problems if p.value == problem)
                    print(f"  - {problem} (confidence: {confidence})")
                print("="*70)
        
        elif choice == "6":
            actions = engine.get_conclusions("action")
            recommendations = engine.get_conclusions("recommendation")
            all_actions = actions + recommendations
            
            if not all_actions:
                print("\n[!] No actions recommended yet. Run inference first!")
            else:
                print("\n" + "="*70)
                print("RECOMMENDED ACTIONS:")
                print("="*70)
                seen = set()
                for action in sorted(all_actions, key=lambda a: a.value):
                    if action.value not in seen:
                        print(f"  - {action.value}")
                        seen.add(action.value)
                print("="*70)
        
        elif choice == "7":
            confirm = input("Reset knowledge base? (y/n): ").strip().lower()
            if confirm == "y":
                engine.reset()
                engine.add_rules([])  # Re-add empty rules list
                engine = create_automotive_diagnostic_system()
                print("[+] Knowledge base reset!")
        
        elif choice == "8":
            print("\n" + "="*70)
            print("EXAMPLE SCENARIO: Engine won't start")
            print("="*70)
            scenario_facts = [
                Fact("symptom", "wont_start", confidence=1.0),
                Fact("symptom", "no_crank_sound", confidence=0.95),
            ]
            print("Adding facts: won't start, no cranking sound")
            engine.add_facts(scenario_facts)
            print("Running inference...")
            engine.infer()
            
            problems = engine.get_conclusions("problem")
            actions = engine.get_conclusions("action")
            
            if problems:
                print("\n[PROBLEMS] Diagnosed:")
                for p in problems:
                    print(f"  - {p.value} (confidence: {p.confidence})")
            
            if actions:
                print("\n[+] Recommended Actions:")
                for a in actions:
                    print(f"  - {a.value}")
        
        elif choice == "9":
            print("\nThank you for using the Expert System. Goodbye!")
            break
        
        else:
            print("Invalid option. Please try again.")


def main():
    """Main entry point"""
    print("\n")
    run_interactive()


if __name__ == "__main__":
    main()
