"""Export des estimations finales."""
import json
from pathlib import Path


def export_results(session, destination):
    result = {
        "project": session["project"],
        "rule": session["rule"],
        "participants": session["participants"],
        "stories": [
            {"id": story["id"], "title": story["title"], "estimate": story.get("estimate")}
            for story in session["stories"]
        ],
        "history": session["history"],
    }
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
