from ASCII.ascii_stade import ascii_stade
from OUTILS.combat import modifier_note, duel_poste
from OUTILS.football import demander_choix, jouer_match

# premier match avec Nancy : le joueur choisit son rôle, et peut tenter un duel.

def page7(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    bonus: int = 0                  
    score: tuple = (0, 0)

    ascii_stade()
    print("Aujourd'hui c'est votre premier match officiel avec", gameState["club"], "contre Sochaux, au stade Marcel-Picot.")
    print("Avant le coup d'envoi, le coach vous demande à quel poste vous voulez jouer :")
    if gameState["poste"] == "gardien":
        print("1 - Jouer haut, presque au milieu de terrain")
        print("2 - Rester prudent sur votre ligne")
        print("3 - Relancer long et vite pour pouvoir lancer les contres")
    else:
        print("1 - Presser haut et courir partout")
        print("2 - Jouer simple et propre")
        print("3 - Tenter de faire la différence seul")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        print("Vous coupez trois attaques avant qu'elles ne commencent. Le coach applaudit.")
        note_ok = modifier_note(gameState, +2)
    elif choix == "2":
        print("Pas d'erreur, pas d'éclat. Une prestation sérieuse !")
        note_ok = modifier_note(gameState, +1)
    elif choix == "3":
        if gameState["poste"] == "gardien":
            print("À la 60ème minute, une de vos relances est interceptée par l'équipe adverse : un attaquant arrive seul vers vous...")
            if duel_poste(gameState, 64):
                print("Vous rattrapez votre erreur avec un arrêt réflexe !")
                note_ok = modifier_note(gameState, +3)
            else:
                print("Il vous dribble et marque. Le coach soupire.")
                note_ok = modifier_note(gameState, -3)
        else:
            print("À la 60ème minute, vous partez seul face au défenseur...")
            if duel_poste(gameState, 64):
                print("Vous l'effacez et marquez !")
                bonus = 1
                note_ok = modifier_note(gameState, +4)
            else:
                print("Vous perdez le ballon et Sochaux part en contre.")
                note_ok = modifier_note(gameState, -3)
    
    score = jouer_match(gameState, gameState["club"], "Sochaux", 63, bonus)
    if score[0] > score[1]:
        print("Première victoire avec votre nouveau club !")
    else:
        print("Pas de victoire ce soir, mais la saison est longue.")
    res = 8
    print("Note :", gameState["note_générale"])
    if note_ok == False:
        res = -1
    return res
