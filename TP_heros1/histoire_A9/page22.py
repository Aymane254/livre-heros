from ASCII.ascii_stade import ascii_stade
from OUTILS.combat import modifier_note, duel_poste
from OUTILS.football import demander_choix, jouer_match

#  demi-finale de coupe : le joueur peut faire l'action décisive, puis le match est simulé.
def page22(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    bonus: int = 0
    score: tuple = (0, 0)
    competition: str = "Ligue Europa"
    adversaire: str = "le Bayern Munich"

    
    if gameState["ligue"] == "Ligue 2":
        competition = "Coupe de France"
        adversaire = "le Paris Saint-Germain"
    elif gameState["note_générale"] >= 75:
        competition = "Ligue des champions"
    gameState["competition"] = competition      
    ascii_stade()
    print("Demi-finale de", competition, "contre", adversaire, "!")
    if gameState["poste"] == "gardien":
        print("Dernière minute, 0-0 : un attaquant adverse part seul vers vous.")
        print("1 - Vous sortez l'affronter")
        print("2 - Vous attendez sur votre ligne")
    else:
        print("Dernière minute du match aller, vous êtes seul face au gardien.")
        print("1 - Vous tentez votre chance")
        print("2 - Vous attendez un coéquipier")
    choix: str = demander_choix("> ", ["1", "2"])

    if choix == "1":
        if duel_poste(gameState, 78) and gameState["poste"] == "gardien":
            print("ARRÊT ! Vous êtes le héros de la soirée.")
            note_ok = modifier_note(gameState, +3)
        elif gameState["poste"] == "gardien":
            print("Il vous dribble... mais son tir touche le poteau. Ouf !")
        elif gameState["note_générale"] + gameState["stat_poste"] >= 140:
            print("BUT ! Vous êtes le héros de la soirée.")
            bonus = 1
            note_ok = modifier_note(gameState, +3)
        else:
            print("Le gardien sort le grand jeu.")
    elif choix == "2" and gameState["poste"] == "gardien":
        print("Vous restez sur votre ligne, sa frappe passe à côté. Le coach aurait voulu plus d'audace.")
        note_ok = modifier_note(gameState, -1)
    elif choix == "2":
        print("Vous avez hésité : l'occasion est perdue.")
        note_ok = modifier_note(gameState, -1)
    score = jouer_match(gameState, gameState["club"], adversaire, 78, bonus)    
    if score[0] >= score[1]:
        if score[0] == score[1]:
            print("Match nul, mais vous aviez gagné 1-0 à l'aller : vous êtes qualifiés pour la finale !")
        else:
            print("Vous êtes qualifiés pour la finale !")
        res = 23
    else:
        print("Éliminés. Le vestiaire est silencieux, la saison se termine.")
        res = 25

    if note_ok == False:
        res = -1
    return res
