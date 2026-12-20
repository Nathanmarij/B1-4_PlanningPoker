import pytest
from src.planning_poker.session import new_session, submit_vote, reveal_votes, start_revote, next_story

BACKLOG = {"project": "Demo", "stories": [{"id": "US-1", "title": "Tâche", "estimate": None}, {"id": "US-2", "title": "Autre", "estimate": None}]}


def make_session(rule="strict"):
    return new_session(BACKLOG, ["Alice", "Bob"], rule)


def test_votes_are_hidden_until_reveal_and_unanimous_vote_validates():
    session = make_session()
    submit_vote(session, "Alice", 5)
    submit_vote(session, "Bob", 5)
    assert session["revealed"] is False
    assert reveal_votes(session) == ("validated", 5)
    assert session["stories"][0]["estimate"] == 5


def test_revote_increments_round_and_clears_votes():
    session = make_session()
    submit_vote(session, "Alice", 3)
    submit_vote(session, "Bob", 5)
    assert reveal_votes(session) == ("revote", None)
    start_revote(session)
    assert session["round_number"] == 2
    assert session["votes"] == {}


def test_cannot_reveal_before_everyone_votes():
    session = make_session()
    submit_vote(session, "Alice", 5)
    with pytest.raises(ValueError):
        reveal_votes(session)


def test_all_coffee_votes_pause_session():
    session = make_session()
    submit_vote(session, "Alice", "coffee")
    submit_vote(session, "Bob", "coffee")
    assert reveal_votes(session) == ("coffee", None)


def test_next_story_requires_current_estimate():
    session = make_session()
    with pytest.raises(ValueError):
        next_story(session)
