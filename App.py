import streamlit as st
import random

st.set_page_config(page_title="Football Predictor", layout="centered")

st.title("⚽ Football Match Predictor")

team1 = st.text_input("Équipe à domicile")
team2 = st.text_input("Équipe à l’extérieur")

if st.button("Analyser le match"):
    if team1 and team2:
        home_win = round(random.uniform(40, 60), 1)
        away_win = round(100 - home_win, 1)
        goals = round(random.uniform(2.0, 4.5), 2)

        st.subheader("📊 Résultats")
        st.write(f"**{team1} chances de victoire:** {home_win}%")
        st.write(f"**{team2} chances de victoire:** {away_win}%")
        st.write(f"⚽ **Total buts attendus:** {goals}")

        if goals > 2.5:
            st.success("Pronostic: Over 2.5 buts")
        else:
            st.warning("Pronostic: Under 2.5 buts")
    else:
        st.error(benfica-real madrid)
