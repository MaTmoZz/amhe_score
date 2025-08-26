import requests
from bs4 import BeautifulSoup
import streamlit as st

# URL du club De Feu et d'Acier
CLUB_URL = "https://hemaratings.com/clubs/details/1155/"

# URL pour obtenir le rang mondial des combattants
RANKING_URL = "https://hemaratings.com/periods/details/?ratingsetid=1"

def get_fighters(club_url):
    response = requests.get(club_url)
    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.content, "html.parser")
    fighters = []

    # Recherche de toutes les tables
    tables = soup.find_all("table", class_="table")

    if len(tables) < 2:
        return []  # Pas de table de combattants trouvée

    # La deuxième table contient les combattants
    fighter_table = tables[1]
    rows = fighter_table.find_all("tr")[1:]  # sauter l'en-tête

    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 2:
            name = cols[0].text.strip()
            rating = cols[1].text.strip()
            # Le pays est maintenant le drapeau français
            country = "🇫🇷"  # Drapeau français
            # Récupérer le rang mondial à partir du classement global
            ranking = get_fighter_ranking(name)
            fighters.append((name, rating, country, ranking))

    return fighters

def get_fighter_ranking(name):
    # Récupérer la page du classement pour obtenir le rang mondial dans la catégorie "Mixed & Men's Steel Longsword - May 2025"
    response = requests.get(RANKING_URL)
    if response.status_code != 200:
        return "Non disponible"

    soup = BeautifulSoup(response.content, "html.parser")

    # Vérifier si la table de classement est bien présente
    tables = soup.find_all("table", class_="table")
    if len(tables) < 1:
        return "Non disponible"

    # Débogage : Afficher le contenu de la première table pour voir si elle contient les informations de rang
    # st.write(str(tables[0]))  # Uncomment this line to see the HTML content of the first table (for debugging)

    ranking_table = tables[0]
    rows = ranking_table.find_all("tr")

    # Débogage : Afficher le contenu des lignes de la table pour identifier la structure
    # st.write(str(rows))  # Uncomment this line to see the rows of the table (for debugging)

    # Chercher le rang du combattant dans la table
    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 2 and name.lower() in cols[1].text.lower():  # comparer avec le nom du combattant
            return cols[0].text.strip()  # Récupérer le rang mondial (colonne Rank)

    return "Non disponible"

# Streamlit UI
st.title("Combattants du club De Feu et d'Acier")

fighters = get_fighters(CLUB_URL)

if fighters:
    st.success(f"{len(fighters)} combattants trouvés :")
    
    # Créer des colonnes pour afficher 2 cartes par ligne
    cols = st.columns(2)

    for i, (name, rating, country, ranking) in enumerate(fighters):
        col = cols[i % 2]  # Choisir la colonne actuelle (alternance entre les deux)
        
        with col:
            st.markdown(f"""
                <div style="border: 2px solid #4CAF50; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2); margin-bottom: 20px;">
                    <h4 style="text-align: center; font-size: 1.5rem; color: #4CAF50;">{name}</h4>
                    <p style="text-align: center;">**Note** : {rating}</p>
                    <p style="text-align: center;">**Pays d'origine** : {country}</p>
                    <p style="text-align: center;">**Classement mondial** : {ranking}</p>
                </div>
            """, unsafe_allow_html=True)
else:
    st.error("Aucun combattant trouvé ou problème de lecture du tableau.")
