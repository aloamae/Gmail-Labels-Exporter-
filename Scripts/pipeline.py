import yaml
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
AGENT_YAML = REPO_ROOT / "mcp-hub" / "agent.yaml"

def exists(path: Path) -> bool:
    if path.is_dir():
        return path.exists() and any(path.iterdir())
    return path.exists()

def check_outputs(step):
    missing = []
    for out in step.get("outputs", []):
        if not exists(REPO_ROOT / out):
            missing.append(out)
    return missing

def main():
    if not AGENT_YAML.exists():
        print("❌ agent.yaml introuvable")
        sys.exit(1)

    with open(AGENT_YAML, "r", encoding="utf-8") as f:
        pipeline = yaml.safe_load(f)["pipeline"]

    print("▶️ Vérification du pipeline\n")

    for step in pipeline:
        step_id = step["id"]
        print(f"🔹 Étape : {step_id}")

        missing = check_outputs(step)
        if missing:
            print("⛔ Gate bloquante : livrables manquants")
            for m in missing:
                print(f"   - {m}")
            print("\n➡️ Arrêt du pipeline.")
            sys.exit(2)
        else:
            print("✅ Gate OK\n")

    print("🎉 Pipeline complet — tous les livrables sont présents.")

if __name__ == "__main__":
    main()
