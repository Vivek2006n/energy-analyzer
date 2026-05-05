import os
import sys
import json
from parser import parse_code
from visitor import EnergyVisitor

def analyze_energy(file_path):
    tree, source = parse_code(file_path)
    if not tree:
        return

    visitor = EnergyVisitor()
    visitor.visit(tree)

    output_data = {
        "scores": {f"line_{line}": score for line, score in visitor.line_scores.items()},
        "warnings": visitor.warnings
    }

    os.makedirs("../output", exist_ok=True)

    with open("../output/energy_map.json", "w") as f:
        json.dump(output_data, f, indent=4)

    print("✅ Done! Check output/energy_map.json")

if __name__ == "__main__":
    analyze_energy(sys.argv[1])