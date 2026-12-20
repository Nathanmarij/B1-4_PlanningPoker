"""!
@file app.py
@brief Interface web Streamlit de l'application Planning Poker B1-4.

Ce module permet de créer une session, importer un backlog, voter, révéler
les estimations, reprendre une sauvegarde et exporter les résultats.
La logique métier est déléguée au package planning_poker.
"""
import json
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
from planning_poker.backlog import load_backlog
from planning_poker.session import new_session, submit_vote, reveal_votes, start_revote, next_story
from planning_poker.storage import save_session, load_session
from planning_poker.export import export_results

st.set_page_config(page_title="Planning Poker B1-4", page_icon="🃏", layout="wide")
st.title("🃏 Planning Poker")
st.caption("Estimation collaborative à l'aveugle — équipe B1-4")

if "session" not in st.session_state:
    st.session_state.session = None
if "last_result" not in st.session_state:
    st.session_state.last_result = None

with st.sidebar:
    st.header("Session")
    uploaded_save = st.file_uploader("Reprendre une sauvegarde JSON", type=["json"], key="restore")
    if uploaded_save and st.button("Charger la sauvegarde", use_container_width=True):
        try:
            st.session_state.session = load_session(uploaded_save)
            st.session_state.last_result = None
            st.success("Session restaurée.")
            st.rerun()
        except Exception as exc:
            st.error(f"Impossible de charger la sauvegarde : {exc}")

    if st.session_state.session:
        session = st.session_state.session
        st.write(f"**Projet :** {session['project']}")
        st.write(f"**Participants :** {len(session['participants'])}")
        st.write(f"**Règle :** {'Stricte' if session['rule'] == 'strict' else 'Médiane'}")
        save_bytes = json.dumps(session, ensure_ascii=False, indent=2).encode("utf-8")
        st.download_button("💾 Télécharger la sauvegarde", save_bytes, "sauvegarde_cafe.json", "application/json", use_container_width=True)
        export_data = {
            "project": session["project"], "rule": session["rule"],
            "participants": session["participants"],
            "stories": [{"id": x["id"], "title": x["title"], "estimate": x.get("estimate")} for x in session["stories"]],
            "history": session["history"],
        }
        st.download_button("📤 Exporter les résultats", json.dumps(export_data, ensure_ascii=False, indent=2), "export_final.json", "application/json", use_container_width=True)
        if st.button("Terminer / réinitialiser la session", use_container_width=True):
            st.session_state.session = None
            st.session_state.last_result = None
            st.rerun()

if st.session_state.session is None:
    st.subheader("Créer une session")
    uploaded_backlog = st.file_uploader("Importer un backlog JSON", type=["json"], key="backlog")
    default_participants = "Alice\nBob\nCharlie"
    participants_text = st.text_area("Participants (un nom par ligne)", value=default_participants, height=100)
    rule_label = st.radio("Règle de validation", ["Stricte : unanimité à chaque tour", "Médiane : unanimité au premier tour, médiane ensuite"])
    if st.button("Créer la session", type="primary", disabled=uploaded_backlog is None):
        try:
            backlog = load_backlog(uploaded_backlog)
            participants = [name.strip() for name in participants_text.splitlines() if name.strip()]
            rule = "strict" if rule_label.startswith("Stricte") else "median"
            st.session_state.session = new_session(backlog, participants, rule)
            st.session_state.last_result = None
            st.rerun()
        except Exception as exc:
            st.error(f"Création impossible : {exc}")
    st.info("Le fichier JSON doit contenir une clé `stories`, avec au minimum un `id` et un `title` par User Story.")
else:
    session = st.session_state.session
    story = session["stories"][session["story_index"]]
    st.subheader(session["project"])
    st.progress((session["story_index"] + 1) / len(session["stories"]), text=f"User Story {session['story_index'] + 1} / {len(session['stories'])}")
    st.markdown(f"### {story['id']} — {story['title']}")
    if story.get("description"):
        st.write(story["description"])
    st.caption(f"Tour {session['round_number']} · règle {'stricte' if session['rule'] == 'strict' else 'médiane'}")

    if not session["revealed"]:
        st.markdown("#### Votes individuels")
        st.warning("Les votes déjà saisis restent cachés. Chaque participant doit sélectionner sa carte à son tour.")
        pending = [p for p in session["participants"] if p not in session["votes"]]
        if pending:
            participant = st.selectbox("Participant qui vote", pending)

            cards = [0, 1, 2, 3, 5, 8, 13, 20, 40, 100]

            choice = st.radio(
                "Choisir une carte",
                cards + ["Carte café"],
                horizontal=True,
                index=None,
                key=f"vote_{session['story_index']}_{session['round_number']}_{participant}"
            )

            if st.button(
                "Enregistrer mon vote",
                type="primary",
                disabled=choice is None
            ):
                submit_vote(
                    session,
                    participant,
                    "coffee" if choice == "Carte café" else choice
                )
                st.rerun()

        else:
            st.success("Tous les participants ont voté. Tu peux révéler les votes.")
        st.write(f"Votes reçus : {len(session['votes'])} / {len(session['participants'])}")
        if st.button("Révéler les votes", disabled=len(session["votes"]) != len(session["participants"])):
            try:
                st.session_state.last_result = reveal_votes(session)
                st.rerun()
            except Exception as exc:
                st.error(str(exc))
    else:
        st.markdown("#### Résultat du vote")
        cols = st.columns(len(session["participants"]))
        for col, participant in zip(cols, session["participants"]):
            vote = session["votes"][participant]
            col.metric(participant, "Café" if vote == "coffee" else str(vote))
        result = st.session_state.last_result
        if result is None and session["history"]:
            last = session["history"][-1]
            result = (last["result"], last["estimate"])
        if result:
            status, estimate = result
            if status == "validated":
                st.success(f"Estimation validée : **{estimate} points**")
                if session["story_index"] + 1 < len(session["stories"]):
                    if st.button("Passer à la User Story suivante", type="primary"):
                        next_story(session)
                        st.session_state.last_result = None
                        st.rerun()
                else:
                    st.balloons()
                    st.success("Toutes les User Stories sont estimées ! Tu peux exporter les résultats.")
            elif status == "coffee":
                st.info("Tout le monde a choisi la carte café : la session est mise en pause. Reprenez le vote quand l'équipe est prête.")
                if st.button("Reprendre le vote après la pause"):
                    start_revote(session)
                    st.session_state.last_result = None
                    st.rerun()
            else:
                st.warning("Les votes ne permettent pas de valider l'estimation. Un nouveau tour est nécessaire.")
                if st.button("Lancer un nouveau tour", type="primary"):
                    start_revote(session)
                    st.session_state.last_result = None
                    st.rerun()

    with st.expander("Progression du backlog"):
        for item in session["stories"]:
            estimate = item.get("estimate")
            st.write(f"{'✅' if estimate is not None else '⬜'} **{item['id']}** — {item['title']} : {estimate if estimate is not None else 'non estimée'}")
