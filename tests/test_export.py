import json
from src.planning_poker.export import export_results


def test_export_results_contains_estimates(tmp_path):
    session = {
        "project": "Demo", "rule": "strict", "participants": ["Alice", "Bob"],
        "stories": [{"id": "US-1", "title": "Créer un compte", "estimate": 5}],
        "history": [],
    }
    path = export_results(session, tmp_path / "export.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["stories"][0]["estimate"] == 5
