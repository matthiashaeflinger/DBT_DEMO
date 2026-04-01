import streamlit as st
import pandas as pd
import os

st.set_page_config(layout="wide")

# -----------------------------
# Chargement des utilisateurs
# -----------------------------
@st.cache_data
def load_users():
    return pd.read_csv("users.csv")

users = load_users()

# -----------------------------
# Session state
# -----------------------------
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "username" not in st.session_state:
    st.session_state.username = ""

# -----------------------------
# LOGIN PAGE
# -----------------------------
def login():

    st.markdown("<h2 style='text-align:center;'>Login</h2>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if username == "" or password == "":
                st.warning("Les champs username et mot de passe doivent être remplie")
            else:
                user = users[
                    (users["name"] == username) &
                    (users["password"] == password)
                ]

                if not user.empty:
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.rerun()
                else:
                    st.error("Identifiants incorrects")

def register():

    st.markdown("<h2 style='text-align:center;'>Créer un compte</h2>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        new_username = st.text_input("Choisir un username")
        new_password = st.text_input("Choisir un mot de passe", type="password")
        new_email = st.text_input("Email")

        if st.button("Créer le compte"):

            if new_username == "" or new_password == "":
                st.warning("Tous les champs doivent être remplis")
                return

            if new_username in users["name"].values:
                st.error("Ce username existe déjà")
                return

            # Création nouvelle ligne
            new_user = {
                "name": new_username,
                "password": new_password,
                "email": new_email,
                "failed_login_attemps": 0,
                "logged_in": False,
                "role": "user"
            }

            # Ajout au CSV
            df = pd.concat([users, pd.DataFrame([new_user])], ignore_index=True)
            df.to_csv("users.csv", index=False)

            st.session_state.authenticated = True
            st.session_state.username = new_username
            st.success("Compte créé et connecté !")
            st.rerun()


# -----------------------------
# PAGE ACCUEIL
# -----------------------------
def home():

    st.markdown(
        "<h1 style='text-align:center;'>Bienvenue sur ma page</h1>",
        unsafe_allow_html=True
    )

    st.image("https://media.tenor.com/96sQtTGIsPQAAAAM/simpsons-homer.gif",
             width=500)

# -----------------------------
# PAGE ALBUM
# -----------------------------
def album():

    st.markdown(
        "<h1 style='text-align:center;'>Bienvenue dans l'album de mon chat 🐱</h1>",
        unsafe_allow_html=True
    )

    images = os.listdir("images")

    cols = st.columns(3)

    for i, image in enumerate(images):
        cols[i % 3].image(f"images/{image}", use_container_width=True)

# -----------------------------
# SIDEBAR (après connexion)
# -----------------------------
if st.session_state.authenticated:

    st.sidebar.button("Déconnexion", on_click=lambda: logout())

    st.sidebar.write(f"Bienvenue {st.session_state.username}")

    page = st.sidebar.radio(
        "",
        ["Accueil", "Les photos de mon chat"]
    )

    if page == "Accueil":
        home()
    else:
        album()

else:
    menu = st.radio("", ["Login", "Créer un compte"])

    if menu == "Login":
        login()
    else:
        register()


# -----------------------------
# LOGOUT
# -----------------------------
def logout():
    st.session_state.authenticated = False
    st.session_state.username = ""
    st.rerun()
