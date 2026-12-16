from OUTILS.combat import modifier_note, duel_poste
from OUTILS.football import demander_choix, ajouter_action, ajouter_trophee, modifier_reputation

#  finale de la Coupe du monde : le joueur a la dernière action du match.

def page30(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    titre: bool = False               

    print("FINALE DE LA COUPE DU MONDE :", gameState["selection"], "contre l'Argentine.")
    print("1-1. Le quatrième arbitre lève le panneau : plus que quelques secondes...")
    
    for seconde in range(10, 0, -1):
        print(seconde, "...")
    if gameState["poste"] == "gardien":
        print("Dernière action : l'attaquant argentin part seul vers votre but !")
        print("1 - Vous l'affrontez en face-à-face")
        print("2 - Vous plongez tout de suite dans ses pieds")
    else:
        print("Le ballon traverse la surface et arrive vers vous.")
        print("1 - Vous contrôlez et allez défier le gardien")
        print("2 - Vous reprenez de volée, sans contrôle")
    choix: str = demander_choix("> ", ["1", "2"])

    if choix == "1":
        if duel_poste(gameState, 82):
            print("C'EST GAGNÉ ! Vous offrez la Coupe du monde à votre pays !")
            ajouter_action(gameState, 1)
            titre = True
        else:
            print("Raté... Prolongation, puis défaite.")
            titre = False
    elif choix == "2":
        
        if gameState["stat_poste"] >= 80:
            print("Geste parfait ! Vous entrez dans l'histoire !")
            ajouter_action(gameState, 1)
            note_ok = modifier_note(gameState, +2)
            titre = True
        else:
            print("Trop tard, trop court. L'Argentine gagne en prolongation.")
            titre = False

    if titre:
        ajouter_trophee(gameState, "Coupe du monde avec " + gameState["selection"])
        modifier_reputation(gameState, +20)
    else:
        print("La Coupe du monde vous échappe. Il faudra rebondir en club.")
    res = 31

    if note_ok == False:
        res = -1
    return res
