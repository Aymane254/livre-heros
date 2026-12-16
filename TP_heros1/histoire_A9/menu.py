from ASCII.ascii_ballon import*
from OUTILS.football import demander_choix, afficher_fiche, infos_origine
# crée le joueur (nom, poste et sa statistique, origine, âge, salaire, club, buts ou arrêts, notes, trophées) et renvoie le dictionnaire gameState.
def menu() -> dict:
    """Création du joueur : retourne le dictionnaire gameState."""
    ascii_ballon()
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    while nom == "" or nom.isdigit():
            print("Le nom ne peut pas être vide ni être un nombre.")
            nom = input("Quel est votre nom ? ")
            
    postes: list = ["gardien", "défenseur", "milieu", "attaquant"]
    print("Quel est votre poste sur le terrain ?")
    for i in range(len(postes)):
        print(i + 1, "-", postes[i])
    choix_poste: str = demander_choix("> ", ["1", "2", "3", "4"])
    poste: str = postes[int(choix_poste) - 1]
    stats_postes: dict = {"gardien": "réflexes", "défenseur": "tacle", "milieu": "vision du jeu", "attaquant": "finition"}
    origines: list = ["France", "Maroc", "Algérie", "Sénégal", "Portugal", "Brésil", "Espagne", "Japon", "Italie"]
    print("Vous êtes né en France. Quelles sont vos origines ?")
    for i in range(len(origines)):
        print(i + 1, "-", origines[i])
    choix_origine: str = demander_choix("> ", ["1", "2", "3", "4", "5", "6","7","8","9"])
    origine: str = origines[int(choix_origine) - 1]

    gameState: dict = {
        "nom": nom,
        "age": 18,
        "salaire": 0,              
        "poste": poste,
        "stat_poste_nom": stats_postes[poste],
        "stat_poste": 65,             
        "club": "aucun",
        "buts": 0,                    
        "arrets": 0,                  
        "note_générale": 64,
        "note_générale_min": 55,      
        "note_générale_max": 100,
        "trophees": [],
        "origine": origine,
        # --- les informations de la carrière ---
        "ligue": "Ligue 2",
        "historique_clubs": [],       
        "numero": 0,                  
        "argent": 0,
        "reputation": 50,             
        "agent": "aucun",
        "selection": "",              
        "fatigue": False,             
        "capitaine": False,
        "role": "",
        "blessures": 0,
        "offre": {},                  
        "competition": "",            
        "reconversion": "",           
        "saison": 1,
        "matchs_saison": 0,
        "actions_saison": 0,          
        "stats_saisons": [],}
    
    print("\nBienvenue,", nom + " ! Votre statistique de poste est :", gameState["stat_poste_nom"])
    print("Sélections qui pourront vous appeler :", infos_origine(origine)["selections"])
    print("Votre note générale va de", gameState["note_générale_min"], "à", gameState["note_générale_max"], ": si elle descend en dessous de", gameState["note_générale_min"], "votre carrière s'arrête.")
    afficher_fiche(gameState)
    return gameState