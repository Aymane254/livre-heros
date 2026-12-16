from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, ajouter_action
# 
# à Guingamp, le joueur doit marquer un penalty pour gagner sa place (ou l'arrêter s'il est gardien).

def page3(gameState: dict) -> int:
    res: int = -2                    
    note_ok: bool = True
    print("Bienvenue", gameState['nom'], "dans notre club !")
    print()
    if gameState["poste"] == "gardien":
        print("Vous avez une occasion de vous affirmer : penalty contre vous à la dernière minute.")
        print("1 - plonger à gauche   2 - plonger à droite   3 - rester au centre   4 - attendre le dernier moment")
        plongeon: str = demander_choix("> ", ["1", "2", "3", "4"])
        if plongeon == "4":
            note_ok = modifier_note(gameState, +5)
            ajouter_action(gameState, 1)
            print("Le tireur hésite, vous ne bougez pas avant lui : ARRÊT ! vous devenez titulaire indiscutable.")
            print("Vous passez à", gameState["note_générale"], "de note")
            res = 6
        elif plongeon == "1" or plongeon == "2":
            note_ok = modifier_note(gameState, -2)
            print("Vous partez trop tôt, le tireur vous prend à contre-pied.")
            print("Votre note est malheureusement descendue à", gameState["note_générale"],"\n")
            res = 6
        elif plongeon == "3":
            note_ok = modifier_note(gameState, -4)
            print("Le ballon file en lucarne. Les supporters sifflent.\n Votre note passe à", gameState["note_générale"])
            res = 6
    else:
        print("Le club vous laisse une occasion pour vous affirmer. Il vous suffira de marquer ce penalty.\n")
        print("1 - petit filet   2 - panenka   3 - lucarne   4 - refuser")
        tir: str = demander_choix("> ", ["1", "2", "3", "4"])
        if tir == "1":
            note_ok = modifier_note(gameState, +5)
            ajouter_action(gameState, 1)
            print("Bon choix ! Le but est à votre nom et le club vous adopte pour de bon.\n")
            print("Vous passez à", gameState["note_générale"], "de note")
            res = 6
        elif tir == "2" or tir == "3":
            note_ok = modifier_note(gameState, -4)
            print("Le gardien avait tout lu et vous empêche de marquer, vous avez déçu tout le monde.")
            print("Votre note est malheureusement descendue à", gameState["note_générale"],"\n")
            res = 6
        elif tir == "4":
            note_ok = modifier_note(gameState, -6)
            print("Vous n'allez plus avoir d'occasion jusqu'à la fin de la saison et êtes maintenant à",gameState["note_générale"],"de note")
            res = 6
    if note_ok == False:
        res = -1
    return res
