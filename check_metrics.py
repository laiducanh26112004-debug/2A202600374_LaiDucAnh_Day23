import json
from pathlib import Path

metrics = json.loads(Path("outputs/metrics.json").read_text())
print(f"Total: {metrics['total_scenarios']}")
print(f"Success rate: {metrics['success_rate']:.2%}")
print(f"Avg nodes: {metrics['avg_nodes_visited']:.2f}")
print(f"Total retries: {metrics['total_retries']}")
print(f"Total interrupts: {metrics['total_interrupts']}")

print("\nScenario Results:")
for scenario in metrics["scenario_metrics"]:
    status = "✓" if scenario["success"] else "✗"
    print(f"{status} {scenario['scenario_id']}: {scenario['expected_route']} -> {scenario['actual_route']}")
