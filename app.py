import random
import streamlit as st

st.set_page_config(page_title="Amigo Secreto - Noël 2026", page_icon="🎁")

# --- CONFIGURATION (Facile à modifier pour le 31 ! ) ---
TITRE = "🎁 Amigo Secreto – Noël 2026"
EVENEMENT = "noel-2026"  # Changer cette valeur pour un nouveau tirage (ex: "nouvel-an-2027")
PARTICIPANTS = [
    "Madame Saw",
    "Loudo",
    "Brouno",
    "Patosse",
    "AnneSoSo",
    "Toineteck",
    "Martincito",
    "Zèle-Zèle",
    "La Mama",
]
# --------------------------------------------------------


def generer_tirage(noms, graine):
    """Génère un tirage circulaire sans auto-attribution ni doublon."""
    rng = random.Random(graine)
    liste_melangee = noms.copy()
    rng.shuffle(liste_melangee)
    # Chaque personne offre un cadeau à la suivante dans la boucle
    return {
        liste_melangee[i]: liste_melangee[(i + 1) % len(liste_melangee)]
        for i in range(len(liste_melangee))
    }


tirage = generer_tirage(PARTICIPANTS, EVENEMENT)

st.title(TITRE)
st.write("Sélectionne ton prénom ci-dessous pour découvrir à qui tu vas offrir un cadeau.")

prenom = st.selectbox("Qui es-tu ?", ["-- Choisis ton prénom --"] + PARTICIPANTS)

if prenom != "-- Choisis ton prénom --":
    if st.button("🎅 Révéler mon tirage", type="primary"):
        destinataire = tirage[prenom]
        st.balloons()
        st.success(f"🎄 Tu offres un cadeau à : **{destinataire}** !")
        st.caption("Chut, garde-le secret jusqu'au 24 au soir !")
