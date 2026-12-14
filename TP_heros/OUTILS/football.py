"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat_dragon
"""

import random

# repose la question tant que la réponse n'est pas un nombre présent dans la liste des choix possibles.
def demander_choix(question: str, choix_valides: list) -> str:
    res: str = input(question)
    while res not in choix_valides:
        print("Choix invalide. Réponses possibles :", choix_valides)
        res = input(question)
    return res

# repose la question tant que la saisie n'est pas un nombre entre un minimum et un maximum, puis le convertit avec int()
def saisir_nombre(question: str, minimum: int, maximum: int) -> int:
    res: int = minimum - 1
    while res < minimum or res > maximum:
        texte: str = input(question)
        que_des_chiffres: bool = texte != ""
        for lettre in texte:             
            if lettre not in "0123456789":
                que_des_chiffres = False
        if que_des_chiffres:
            res = int(texte)             
        if res < minimum or res > maximum:
            print("Entrez un nombre entre", minimum, "et", maximum)
            res = minimum - 1
    return res

# renvoie True avec un certain pourcentage de chances, grâce à un tirage au hasard.
def chance(pourcentage: int) -> bool:
    res: bool = False
    if random.randint(1, 100) <= pourcentage:
        res = True
    return res

# renvoie ce que l'origine choisie par le joueur change dans l'histoire (sélections, compétition, club du pays, monnaie)
def infos_origine(origine: str) -> dict:
    res: dict = {}
    origines: dict = {
        "France": {"selections": ["France"], "coupe": "Euro",
                   "club_pays": ("US Quartier", "National 3"), "devise": ("euros", 1.0)},
        "Maroc": {"selections": ["France", "Maroc"], "coupe": "Coupe d'Afrique des nations",
                  "club_pays": ("Wydad Casablanca", "Botola Pro"), "devise": ("dirhams", 10.8)},
        "Algérie": {"selections": ["France", "Algérie"], "coupe": "Coupe d'Afrique des nations",
                    "club_pays": ("MC Alger", "Ligue 1 algérienne"), "devise": ("dinars", 145.0)},
        "Sénégal": {"selections": ["France", "Sénégal"], "coupe": "Coupe d'Afrique des nations",
                    "club_pays": ("Casa Sports", "Ligue 1 sénégalaise"), "devise": ("francs CFA", 655.96)},
        "Portugal": {"selections": ["France", "Portugal"], "coupe": "Euro",
                     "club_pays": ("Sporting Portugal", "Portugal"), "devise": ("euros", 1.0)},
        "Brésil": {"selections": ["France", "Brésil"], "coupe": "Copa América",
                   "club_pays": ("Flamengo", "Brasileirão"), "devise": ("reais", 5.4)},
        "Espagne": {"selections": ["France", "Espagne"], "coupe": "Euro",
                    "club_pays": ("Real Betis", "Espagne"), "devise": ("euros", 1.0)},
        "Japon": {"selections": ["France", "Japon"], "coupe": "Coupe d'Asie",
                  "club_pays": ("Kashima Antlers", "J1 League"), "devise": ("yens", 160.0)},
        "Italie": {"selections": ["France", "Italie"], "coupe": "Euro",
                   "club_pays": ("AS Rome", "Italie"), "devise": ("euros", 1.0)},
    }
    res = origines[origine]
    return res

# calcule le salaire annuel à partir du salaire de base de la ligue, de la note générale et de la commission de l'agent
def calculer_salaire(gameState: dict) -> int:
    res: int = 0
    salaires: dict = {
        "National 3": 20000, "Ligue 2": 150000, "Ligue 1": 600000,
        "Ligue 1 sénégalaise": 60000, "Ligue 1 algérienne": 250000, "Botola Pro": 300000,
        "Brasileirão": 1500000, "Portugal": 800000, "Allemagne": 2000000, "Espagne": 3000000,
        "Angleterre": 4000000, "Arabie saoudite": 25000000, "MLS": 6000000,
         "J1 League": 1000000, "Italie": 2500000,
    }
    res = salaires[gameState["ligue"]] * gameState["note_générale"] // 70
    if gameState["agent"] == "star":
        res = res * 105 // 100        
    elif gameState["agent"] == "sérieux":
        res = res * 95 // 100      
    return res

# fait signer le joueur dans un nouveau club : met à jour le club, la ligue, l'historique des clubs et le salaire dans la fiche du joueur
def changer_club(gameState: dict, club: str, ligue: str) -> None:
    gameState["club"] = club
    gameState["ligue"] = ligue
    gameState["historique_clubs"].append(club)
    gameState["salaire"] = calculer_salaire(gameState)
    print(">>> Vous jouez maintenant à", club, "(" + ligue + ") - salaire :", gameState["salaire"], "euros par an")

# ajoute des buts ou des arrêts pour un gardien au total de la carrière et à celui de la saison.
def ajouter_action(gameState: dict, nombre: int) -> None:
    if gameState["poste"] == "gardien":
        gameState["arrets"] = gameState["arrets"] + nombre
    else:
        gameState["buts"] = gameState["buts"] + nombre
    gameState["actions_saison"] = gameState["actions_saison"] + nombre

# ajoute ou retire des points de réputation en gardant la valeur entre 0 et 100.
def modifier_reputation(gameState: dict, ajout: int) -> None:
    gameState["reputation"] = gameState["reputation"] + ajout
    if gameState["reputation"] > 100:
        gameState["reputation"] = 100
    elif gameState["reputation"] < 0:
        gameState["reputation"] = 0
    print("Réputation :", gameState["reputation"], "/ 100")

# ajoute de l'argent ou en retire sur le compte du joueur et affiche le nouveau solde
def gagner_argent(gameState: dict, montant: int) -> None:
    gameState["argent"] = gameState["argent"] + montant
    print(montant, "euros -> compte en banque :", gameState["argent"], "euros")

# ajoute un trophée à la liste des trophées du joueur et l'annonce.
def ajouter_trophee(gameState: dict, trophee: str) -> None:
    gameState["trophees"].append(trophee)
    print("*** NOUVEAU TROPHÉE :", trophee, "***")

#  affiche la fiche du joueur avec toutes les informations créées dans le menu
def afficher_fiche(gameState: dict) -> None:
    print("+------------------- FICHE JOUEUR -------------------+")
    print("  Nom      :", gameState["nom"], "- origine :", gameState["origine"])
    print("  Âge      :", gameState["age"], "ans")
    print("  Poste    :", gameState["poste"], "-", gameState["stat_poste_nom"], ":", gameState["stat_poste"], "/ 100")
    print("  Club     :", gameState["club"])
    print("  Salaire  :", gameState["salaire"], "euros par an, soit", gameState["salaire"] // 12, "par mois")
    if gameState["poste"] == "gardien":
        print("  Arrêts   :", gameState["arrets"])
    else:
        print("  Buts     :", gameState["buts"])
    print("  Note     :", gameState["note_générale"], "(min", gameState["note_générale_min"], "- max", str(gameState["note_générale_max"]) + ")")
    print("  Trophées :", gameState["trophees"])
    print("+----------------------------------------------------+")

# simule un match en 6 périodes de 15 minutes, compte les buts ou les arrêts du joueur, et renvoie le score sous forme de tuple.
def jouer_match(gameState: dict, equipe: str, adversaire: str, force_adversaire: int, bonus: int) -> tuple:
    buts_equipe: int = bonus
    buts_adverses: int = 0
    ecart: int = gameState["note_générale"] - force_adversaire
    for minute in range(15, 91, 15):
        if chance(18 + ecart):
            buts_equipe = buts_equipe + 1
            print(str(minute) + "e minute : BUT pour", equipe, "!")
        if chance(18 - ecart):
            buts_adverses = buts_adverses + 1
            print(str(minute) + "e minute : but pour", adversaire, "...")
    actions: int = bonus
    if gameState["poste"] == "gardien":
        actions = gameState["stat_poste"] // 20          
    elif chance(gameState["stat_poste"] // 3):
        actions = actions + 1
        buts_equipe = buts_equipe + 1                  
    ajouter_action(gameState, actions)
    gameState["matchs_saison"] = gameState["matchs_saison"] + 1
    print("Score :", equipe, buts_equipe, "-", buts_adverses, adversaire)
    if gameState["poste"] == "gardien":
        print("Vos arrêts pendant le match :", actions)
    else:
        print("Vos buts pendant le match :", actions)
    res = (buts_equipe, buts_adverses)
    return res

# ajoute la ligne de la saison au tableau des saisons , verse le salaire, vieillit le joueur d'un an et remet les compteurs à zéro.
def enregistrer_saison(gameState: dict) -> None:
    ligne: list = [gameState["saison"], gameState["age"], gameState["club"],
                   gameState["matchs_saison"], gameState["actions_saison"], gameState["note_générale"]]
    gameState["stats_saisons"].append(ligne)
    print("Salaire de la saison", gameState["saison"], ":", gameState["salaire"], "euros")
    gagner_argent(gameState, gameState["salaire"])
    gameState["saison"] = gameState["saison"] + 1
    gameState["age"] = gameState["age"] + 1
    gameState["matchs_saison"] = 0
    gameState["actions_saison"] = 0
    gameState["salaire"] = calculer_salaire(gameState)   

# joue une saison entière d'un coup parmi plusieurs au hasard qui change les matchs, les buts et la note.
def saison_rapide(gameState: dict, nb_matchs: int) -> None:
    evenements: list = [
        ("Saison exceptionnelle, vous êtes élu joueur du mois deux fois", 3, 2),
        ("Bonne saison, régulière du début à la fin", 1, 0),
        ("Saison moyenne, avec des hauts et des bas", 0, -2),
        ("Blessure à la cheville en hiver, deux mois d'absence", -2, -10),
        ("Conflit avec le nouveau coach, vous perdez votre place", -2, -8),
        ("Le club joue la Coupe d'Europe : beaucoup de matchs", 1, 6),
    ]
    taux: dict = {"gardien": 300, "défenseur": 8, "milieu": 20, "attaquant": 45}   
    evenement: tuple = random.choice(evenements)
    matchs: int = nb_matchs + evenement[2]
    actions: int = matchs * taux[gameState["poste"]] * gameState["stat_poste"] // 7000
    actions = actions * random.randint(70, 130) // 100
    print("Saison", gameState["saison"], "à", gameState["club"], ":", evenement[0] + ".")
    if gameState["poste"] == "gardien":
        print("   ", actions, "arrêts en", matchs, "matchs.")
    else:
        print("   ", actions, "buts en", matchs, "matchs.")
    nouvelle_note: int = gameState["note_générale"] + evenement[1]
    if nouvelle_note > gameState["note_générale_min"] and nouvelle_note <= gameState["note_générale_max"]:
        gameState["note_générale"] = nouvelle_note
    print("    Note en fin de saison :", gameState["note_générale"])
    ajouter_action(gameState, actions)
    gameState["matchs_saison"] = gameState["matchs_saison"] + matchs
    enregistrer_saison(gameState)

#  affiche le tableau de toutes les saisons, les totaux et la meilleure saison 
def afficher_carriere(gameState: dict) -> None:
    tableau: list = gameState["stats_saisons"]
    total_matchs: int = 0
    total_actions: int = 0
    meilleure: int = 0                  
    print("Saison | Age | Club | Matchs | Buts ou arrêts | Note")
    for i in range(len(tableau)):
        print(tableau[i][0], "|", tableau[i][1], "|", tableau[i][2], "|", tableau[i][3], "|", tableau[i][4], "|", tableau[i][5])
        total_matchs = total_matchs + tableau[i][3]
        total_actions = total_actions + tableau[i][4]
        if tableau[i][4] > tableau[meilleure][4]:
            meilleure = i
    print("TOTAL :", total_matchs, "matchs,", total_actions, "buts ou arrêts")
    if len(tableau) > 0:
        print("Meilleure saison : saison", tableau[meilleure][0], "à", tableau[meilleure][2])

# garde les clubs que le joueur peut rejoindre, les affiche et renvoie celui choisi 
def choisir_club(gameState: dict, catalogue: list) -> dict:
    res: dict = {}
    offres: list = []
    for club in catalogue:
        exigence: int = club["note_min"]
        if "pays" in club and club["pays"] == gameState["origine"]:
            exigence = exigence - 4
        if gameState["agent"] == "star":
            exigence = exigence - 3       # l'agent star ouvre plus de portes
        if gameState["note_générale"] >= exigence and club["nom"] != gameState["club"]:
            offres.append(club)
    if len(offres) == 0:
        print("Aucun club ne vous a fait d'offre. Vous restez à", gameState["club"] + ".")
    else:
        choix_possibles: list = ["0"]
        for i in range(len(offres)):
            print(i + 1, "-", offres[i]["nom"], "(" + offres[i]["ligue"] + ")")
            choix_possibles.append(str(i + 1))
        print("0 - Rester à", gameState["club"])
        choix: str = demander_choix("> ", choix_possibles)
        if choix != "0":
            res = offres[int(choix) - 1]
    return res


