"""
Example: Weather-based Plant Watering Advisor
Demonstrates rule-based inference for garden care recommendations
"""

from rule_engine import RuleEngine, Fact, create_rule


def create_plant_watering_system():
    """
    Create a plant watering advisory expert system
    Determines watering schedules based on weather and plant conditions
    """
    engine = RuleEngine()
    
    # Rule 1: High temperature + Low humidity → Increase watering
    rule1 = create_rule(
        name="High Temperature Warning",
        condition_names=[
            "temperature > 30°C",
            "humidity < 40%"
        ],
        conditions=[
            lambda facts: engine.has_fact("condition", "high_temp"),
            lambda facts: engine.has_fact("condition", "low_humidity")
        ],
        conclusions=[
            Fact("recommendation", "water_more_frequently", confidence=0.95),
            Fact("finding", "drought_risk", confidence=0.9)
        ]
    )
    
    # Rule 2: Recent rain + High soil moisture → Reduce watering
    rule2 = create_rule(
        name="Wet Conditions",
        condition_names=[
            "recent rain",
            "high soil moisture"
        ],
        conditions=[
            lambda facts: engine.has_fact("weather", "recent_rain"),
            lambda facts: engine.has_fact("condition", "high_soil_moisture")
        ],
        conclusions=[
            Fact("recommendation", "reduce_watering", confidence=0.85),
            Fact("finding", "waterlogging_risk", confidence=0.7)
        ]
    )
    
    # Rule 3: Drought risk + Sensitive plants → Urgent action needed
    rule3 = create_rule(
        name="Drought Risk for Sensitive Plants",
        condition_names=[
            "drought risk detected",
            "sensitive plants present"
        ],
        conditions=[
            lambda facts: engine.has_fact("finding", "drought_risk"),
            lambda facts: engine.has_fact("plant_type", "sensitive")
        ],
        conclusions=[
            Fact("action", "install_irrigation_system", confidence=0.8),
            Fact("action", "apply_mulch", confidence=0.85),
            Fact("urgency", "high")
        ]
    )
    
    # Rule 4: Waterlogging risk + Sensitive plants → Drainage action
    rule4 = create_rule(
        name="Waterlogging Risk Management",
        condition_names=[
            "waterlogging risk detected",
            "sensitive plants present"
        ],
        conditions=[
            lambda facts: engine.has_fact("finding", "waterlogging_risk"),
            lambda facts: engine.has_fact("plant_type", "sensitive")
        ],
        conclusions=[
            Fact("action", "improve_drainage", confidence=0.85),
            Fact("action", "reduce_watering_frequency", confidence=0.9),
            Fact("urgency", "high")
        ]
    )
    
    # Rule 5: High urgency + Drought risk → Contact horticulturist
    rule5 = create_rule(
        name="Critical Condition Alert",
        condition_names=[
            "urgent action required",
            "drought or waterlogging risk"
        ],
        conditions=[
            lambda facts: engine.has_fact("urgency", "high"),
            lambda facts: engine.has_fact("finding", "drought_risk") or 
                         engine.has_fact("finding", "waterlogging_risk")
        ],
        conclusions=[
            Fact("recommendation", "consult_horticulturist", confidence=0.7),
            Fact("reminder", "monitor_daily")
        ]
    )
    
    # Rule 6: Normal conditions → Standard care
    rule6 = create_rule(
        name="Normal Conditions",
        condition_names=[
            "no drought or waterlogging risk",
            "no urgency detected"
        ],
        conditions=[
            lambda facts: not (engine.has_fact("finding", "drought_risk") or 
                             engine.has_fact("finding", "waterlogging_risk")),
            lambda facts: not engine.has_fact("urgency", "high")
        ],
        conclusions=[
            Fact("recommendation", "standard_watering_schedule", confidence=0.9),
            Fact("frequency", "every_2_3_days")
        ]
    )
    
    engine.add_rules([rule1, rule2, rule3, rule4, rule5, rule6])
    return engine


def run_weather_scenario(scenario_name, facts):
    """
    Run a specific weather scenario
    
    Args:
        scenario_name: Name of the scenario
        facts: List of facts to add
    """
    print("\n" + "="*70)
    print(f"SCENARIO: {scenario_name}")
    print("="*70)
    
    engine = create_plant_watering_system()
    
    print("\n[INFO] Initial Conditions:")
    for fact in facts:
        print(f"  - {fact.name}: {fact.value}")
    
    engine.add_facts(facts)
    
    print("\n[*] Running inference...")
    engine.infer()
    
    # Display results
    recommendations = engine.get_conclusions("recommendation")
    actions = engine.get_conclusions("action")
    findings = engine.get_conclusions("finding")
    urgency = engine.get_conclusions("urgency")
    
    if findings:
        print("\n[DATA] Findings:")
        for finding in sorted(set(f.value for f in findings)):
            print(f"  - {finding}")
    
    if urgency:
        print(f"\n[ALERT] Urgency Level: {urgency[0].value.upper()}")
    
    if recommendations:
        print("\n[ADVICE] Recommendations:")
        for rec in sorted(set(r.value for r in recommendations)):
            print(f"  - {rec}")
    
    if actions:
        print("\n[ACTION] Actions to Take:")
        for action in sorted(set(a.value for a in actions)):
            print(f"  - {action}")
    
    print("\n" + "-"*70)


def run_all_scenarios():
    """Run multiple weather scenarios"""
    
    print("\n" + "="*80)
    print("PLANT WATERING ADVISORY EXPERT SYSTEM")
    print("Multi-scenario Demonstration")
    print("="*80)
    
    # Scenario 1: Hot and dry conditions
    scenario1 = [
        Fact("condition", "high_temp", confidence=0.95),
        Fact("condition", "low_humidity", confidence=0.9),
        Fact("plant_type", "sensitive", confidence=1.0),
        Fact("condition", "low_soil_moisture", confidence=0.8),
    ]
    run_weather_scenario("Hot & Dry Conditions", scenario1)
    
    # Scenario 2: Rainy conditions
    scenario2 = [
        Fact("weather", "recent_rain", confidence=1.0),
        Fact("condition", "high_soil_moisture", confidence=0.95),
        Fact("plant_type", "sensitive", confidence=1.0),
    ]
    run_weather_scenario("Recent Rain - Wet Conditions", scenario2)
    
    # Scenario 3: Normal weather
    scenario3 = [
        Fact("condition", "moderate_temp", confidence=0.85),
        Fact("condition", "moderate_humidity", confidence=0.85),
        Fact("plant_type", "hardy", confidence=1.0),
        Fact("condition", "moderate_soil_moisture", confidence=0.85),
    ]
    run_weather_scenario("Normal Weather Conditions", scenario3)
    
    # Scenario 4: Extreme drought
    scenario4 = [
        Fact("condition", "high_temp", confidence=1.0),
        Fact("condition", "low_humidity", confidence=1.0),
        Fact("plant_type", "sensitive", confidence=1.0),
        Fact("condition", "low_soil_moisture", confidence=1.0),
        Fact("weather", "no_rain_forecast", confidence=1.0),
    ]
    run_weather_scenario("Extreme Drought Warning", scenario4)
    
    print("\n" + "="*80)
    print("SCENARIO ANALYSIS COMPLETE")
    print("="*80 + "\n")


if __name__ == "__main__":
    run_all_scenarios()
