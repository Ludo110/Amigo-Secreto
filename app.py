import os
import random
import time
import streamlit as st

st.set_page_config(
    page_title="Amigo Secreto - Noël 2026",
    page_icon="🎁",
    layout="centered",
)

PARTICIPANTS = [
    "madame_saw",
    "loudo",
    "brouno",
    "patosse",
    "annesoso",
    "toineteck",
    "martincito",
    "zele_zele",
    "la_mama",
    "ougo",
]

EMOJIS = {
    "madame_saw": "🤶",
    "loudo": "🧔",
    "brouno": "🎅",
    "patosse": "🕶️",
    "annesoso": "🎄",
    "toineteck": "⛄",
    "martincito": "🧝",
    "zele_zele": "✨",
    "la_mama": "🎁",
    "ougo": "🔔",
}

PHOTOS_DIR = "photos"
ACCUEIL_PATH = os.path.join(PHOTOS_DIR, "accueil.jpg")

# --- STYLE VISUEL DE NOËL ---
st.markdown(
    """
    <style>
        .main {
            background-color: #fcf8f2;
        }
        .stButton > button {
            background-color: #c62828;
            color: white;
            border-radius: 10px;
            border: none;
            font-weight: bold;
            padding: 0.6rem 1.2rem;
        }
        .stButton > button:hover {
            background-color: #a81c1c;
            color: white;
        }
        .resultat-box {
            padding: 20px;
            border-radius: 15px;
            background-color: #ffffff;
            border: 2px solid #2e7d32;
            text-align: center;
            margin-top: 16px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def generer_tirage(participants: list[str], seed: int = 2026) -> dict[str, str]:
    """Génère une attribution circulaire/dérangement déterministe pour tous les participants."""
    rng = random.Random(seed)
    ordre = participants.copy()
    rng.shuffle(ordre)
    return {ordre[i]: ordre[(i + 1) % len(ordre)] for i in range(len(ordre))}


def afficher_avatar(pseudo: str, largeur: int = 220) -> None:
    """Affiche la photo du participant si présente dans photos/, sinon un émoji."""
    chemin_photo = os.path.join(PHOTOS_DIR, f"{pseudo}.jpg")
    if os.path.exists(chemin_photo):
        st.image(chemin_photo, width=largeur)
    else:
        st.markdown(
            f"<div style='font-size: 72px; text-align: center;'>{EMOJIS.get(pseudo, '🎅')}</div>",
            unsafe_allow_html=True,
        )


if "tirages" not in st.session_state:
    st.session_state.tirages = generer_tirage(PARTICIPANTS, seed=2026)

st.title("🎁 Amigo Secreto – Noël 2026")
st.write("Tire un nom au sort, tu fais un cadeau à cette personne, et garde le secret. À la distribution, à chacun de démasquer son bienfaiteur.")

# Image d'accueil commune
if os.path.exists(ACCUEIL_PATH):
    st.image(ACCUEIL_PATH, use_container_width=True)

options_selection = ["— Choisis ton prénom —"] + PARTICIPANTS
choix = st.selectbox("Choisis ton prénom :", options=options_selection, index=0)

if choix != "— Choisis ton prénom —":
    st.subheader(f"C'est bien toi, {choix} {EMOJIS.get(choix, '🎅')} ?")
    afficher_avatar(choix, largeur=220)

    if st.button("🎲 Tirer au sort mon Amigo Secreto !"):
        with st.spinner("Mélange des lutins de Noël en cours..."):
            time.sleep(0.8)
        destinataire = st.session_state.tirages[choix]
        st.markdown(
            f"""
            <div class="resultat-box">
                <h3>🎄 Ton Amigo Secreto est :</h3>
                <h2 style="color: #c62828;">{destinataire}</h2>
            </div>
            """,
            unsafe_allow_html=True,
        )
        afficher_avatar(destinataire, largeur=200)
