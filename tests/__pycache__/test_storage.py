from src.planning_poker.storage import save_session, load_session
from src.planning_poker.session import new_session


def test_save_and_reload_session(tmp_path):
    session = new_session({"project": "Demo", "stories": [{"id": "US-1", "title": "Tâche", "estimate": None}]}, ["Alice", "Bob"], "median")
    path = tmp_path / "session.json"
    save_session(session, path)
    restored = load_session(path)
    assert restored["project"] == "Demo"
    assert restored["participants"] == ["Alice", "Bob"]
    assert restored["rule"] == "median"
