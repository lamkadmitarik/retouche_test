import streamlit as st
import pandas as pd
import os

# 1. Configuration de la page
st.set_page_config(page_title="Assistant Retouche Renault", layout="wide")

# 2. Titre et Logo
st.title("🔧 Assistant Digital - Zone Retouche")
st.subheader("Smart Industry PFE Prototype")

# 3. Charger la Base de Données (Le fichier CSV)
# On utilise un cache pour ne pas recharger le fichier à chaque clic (Optimisation)
# 3. Charger la Base de Données (Version Robuste)
@st.cache_data
def load_data():
    try:
        # encoding='latin1' règle le problème des accents Windows
        df = pd.read_csv("defauts.csv", sep=None, engine='python', encoding='latin1')
        
        # Nettoyage des espaces invisibles
        df.columns = df.columns.str.strip()
        
        return df
    except Exception as e:
        st.error(f"Erreur de lecture du fichier : {e}")
        return pd.DataFrame()

df = load_data()

# 4. Zone de Recherche (L'interface Opérateur)
st.markdown("---")
col1, col2 = st.columns([1, 2])

with col1:
    st.info("Scan ou Entrée Manuelle")
    # Hna fin l'opérateur kaykteb Code (ex: C198)
    code_input = st.text_input("Entrez le Code Défaut (ex: C198):").upper()
    bouton_search = st.button("Rechercher la Solution 🔍")

# 5. Affichage des Résultats
with col2:
    if bouton_search and code_input:
        # On filtre la base de données pour trouver le code
        resultat = df[df['Code_Defaut'] == code_input]
        
        if not resultat.empty:
            # On récupère les infos
            desc = resultat.iloc[0]['Description']
            sol = resultat.iloc[0]['Solution']
            img_path = resultat.iloc[0]['Image_Path']
            
            # Affichage "Carte Identité" du défaut
            st.success(f"✅ Défaut Trouvé : {code_input}")
            st.warning(f"**Problème :** {desc}")
            st.info(f"**Action à faire :** {sol}")
            
            # Affichage de l'image
            if os.path.exists(img_path):
                st.image(img_path, caption=f"Vue détaillée - {code_input}", width=500)
            else:
                st.error("Image non trouvée dans le dossier.")
        else:
            st.error("❌ Ce code n'existe pas dans la base de données.")