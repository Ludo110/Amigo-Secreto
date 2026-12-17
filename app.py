import os
import random
import time
import streamlit as st

st.set_page_config(
    page_title="Amigo Secreto - Noël 2026", page_icon="🎁", layout="centered"
)

# --- STYLE VISUEL DE NOËL ---
st.markdown(
    """
    <style>
    .main {
        background-color: #fcf8f2;
    }
    .card {
        padding: 20px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        text-align: center;
        margin-bottom: 20px;
        border: 2px solid #e63946;
    }
    .festive-title {
        color: #b71c1c;
        font-family: 'Arial Black', sans-serif;
        text-align: center;
    }
    .dest-card {
        background: linear-gradient(135deg, #1b4332, #2d6a4f);
        color: white;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(27, 67, 50, 0.4);
        text-align: center;
        border: 3px solid #f4a261;
        margin-top: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- CONFIGURATION ---
TITRE = "🎁 Amigo Secreto – Noël 2026"
EVENEMENT = "noel-2026"  # Changer cette valeur pour un nouveau tirage (ex: "nouvel-an-2027")

# Association prénom -> nom de fichier dans le dossier photos/ (.jpg, .png ou .gif)
PARTICIPANTS_INFOS = {
    "Madame Saw": {"file": "madame_saw.jpg", "emoji": "🤶"},
    "Loudo": {"file": "loudo.jpg", "emoji": "🧔"},
    "Brouno": {"file": "brouno.jpg", "emoji": "🎄"},
    "Patosse": {"file": "patosse.jpg", "emoji": "🎅"},
    "AnneSoSo": {"file": "annesoso.jpg", "emoji": "✨"},
    "Toineteck": {"file": "toineteck.jpg", "emoji": "🎁"},
    "Martincito": {"file": "martincito.jpg", "emoji": "⛄"},
    "Zèle-Zèle": {"file": "zele_zele.jpg", "emoji": "🦌"},
    "La Mama": {"file": "la_mama.jpg", "emoji": "🍪"},
    "Ougo": {"file": "ougo.jpg", "emoji": "🌟"},
}

PARTICIPANTS = list(PARTICIPANTS_INFOS.keys())


def generer_tirage(noms, graine):
    """Génère un tirage circulaire déterministe sans auto-attribution ni doublon."""
    rng = random.Random(graine)
    liste_melangee = noms.copy()
    rng.shuffle(liste_melangee)
    return {
        liste_melangee[i]: liste_melangee[(i + 1) % len(liste_melangee)]
        for i in range(len(liste_melangee))
    }


tirage = generer_tirage(PARTICIPANTS, EVENEMENT)

st.markdown(
    f"<h1 class='festive-title'>{TITRE}</h1>", unsafe_allow_html=True
)
st.write(
    "<p style='text-align:center; font-size:1.1rem; color:#4a4a4a;'>Trouve ton prénom, vérifie ta photo, et découvre qui sera ton Amigo Secreto ! 🤫</p>",
    unsafe_allow_html=True,
)

prenom = st.selectbox(
    "Choisis ton prénom :", ["-- Sélectionne ton prénom --"] + PARTICIPANTS
)

if prenom != "-- Sélectionne ton prénom --":
    infos_perso = PARTICIPANTS_INFOS[prenom]
    chemin_photo_perso = f"photos/{infos_perso['file']}"

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown(f"### C'est bien toi, {prenom} {infos_perso['emoji']} ?")

    if os.path.exists(chemin_photo_perso):
        st.image(chemin_photo_perso, width=180)
    else:
        st.markdown(
            f"<div style='font-size:5rem; text-align:center;'>{infos_perso['emoji']}</div>",
            unsafe_allow_html=True,
        )

    if st.button("🎲 Tirer au sort mon Amigo Secreto !", type="primary"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        suspense_messages = [
            "✨ Mélange de la hotte du Père Noël...",
            "🦌 Vérification de la liste des lutins...",
            "🎁 Emballage du secret...",
            "🔔 Ding dong ! C'est prêt !",
        ]

        for i, msg in enumerate(suspense_messages):
            status_text.markdown(
                f"<p style='text-align:center; font-weight:bold; color:#b71c1c;'>{msg}</p>",
                unsafe_allow_html=True,
            )
            for j in range(25):
                progress_bar.progress(i * 25 + j)
                time.sleep(0.015)

        status_text.empty()
        progress_bar.empty()

        destinataire = tirage[prenom]
        infos_dest = PARTICIPANTS_INFOS[destinataire]
        chemin_photo_dest = f"photos/{infos_dest['file']}"

        st.balloons()
        st.snow()

        st.markdown("<div class='dest-card'>", unsafe_allow_html=True)
        st.markdown(
            "<h2>🎉 Tu es l'Amigo Secreto de :</h2>", unsafe_allow_html=True
        )

        if os.path.exists(chemin_photo_dest):
            st.image(chemin_photo_dest, width=220)
        else:
            st.markdown(
                f"<div style='font-size:6rem; text-align:center;'>{infos_dest['emoji']}</div>",
                unsafe_allow_html=True,
            )

        st.markdown(
            f"<h1 style='color:#f4a261; margin-top:10px;'>{destinataire} {infos_dest['emoji']}</h1>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<p style='font-style:italic; font-size:1.1rem;'>Chut ! Garde le secret bien au chaud jusqu'au 24 décembre au soir ! 🤫🎄</p>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
