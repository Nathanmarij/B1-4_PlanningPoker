import json
import pytest
from src.planning_poker.backlog import load_backlog, validate_backlog


def test_validate_backlog_normalise_stories():
    result = validate_backlog({"project": "Demo", "stories": [{"id": "US-1", "title": "Titre"}]})
    assert result["stories"][0]["id"] == "US-1"
    assert result["stories"][0]["estimate"] is None


def test_validate_backlog_refuse_titre_vide():
    with pytest.raises(ValueError):
        validate_backlog({"stories": [{"id": "US-1", "title": " "}]})


def test_load_backlog_from_json_file(tmp_path):
    path = tmp_path / "backlog.json"
    path.write_text(json.dumps({"stories": [{"title": "Une tâche"}]}), encoding="utf-8")
    assert load_backlog(path)["stories"][0]["title"] == "Une tâche"
