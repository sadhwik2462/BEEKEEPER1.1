from modules.static_validator import run_static_validation
from modules.attack_simulator import evaluate_attack_scenarios
from modules.ml_analyzer import run_ml_analysis
from modules.llm_advisor import generate_feedback

def main():
    print("[1/4] Running Static Validation Module (Live SSH Audit)...")
    static_report = run_static_validation()
    print(f"      Realism Score: {static_report['realism_score_pct']}%")
    if static_report["issues_found"]:
        for issue in static_report["issues_found"]:
            print(f"       -> ⚠️ {issue}")

    print("\n[2/4] Running Predefined Attack Simulator Module (Live SSH Playbooks)...")
    attack_report = evaluate_attack_scenarios()
    print(f"      Passed Scenarios: {attack_report['scenarios_passed']}/{attack_report['total_scenarios_run']}")

    print("\n[3/4] Running ML & Predictive Analytics Module (Parsing cowrie.json)...")
    ml_report = run_ml_analysis()
    print(f"      Behavioral Clusters Found: {list(ml_report['behavioral_clusters'].keys())}")
    print("      Top Markov Exit Triggers:")
    for trigger, prob in list(ml_report['predicted_exit_probabilities'].items())[:3]:
        print(f"       -> {trigger}: {prob * 100:.0f}% exit probability")

    print("\n[4/4] Querying Cloud Gemini 2.5 Flash for Optimization Fixes...")
    recommendations = generate_feedback(static_report, attack_report, ml_report)

    print("\n" + "="*70)
    print("🤖 BEEKEEPER AI OPTIMIZATION & DECEPTION REPORT")
    print("="*70 + "\n")
    print(recommendations)
    print("\n" + "="*70)

if __name__ == "__main__":
    main()