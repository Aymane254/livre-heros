from ASCII.ascii_stade import ascii_stade
from OUTILS.combat import modifier_note, duel_poste
from OUTILS.football import demander_choix, jouer_match, ajouter_action, modifier_reputation

# choc contre Marseille : le joueur fait un choix décisif à la 75e minute.
def page13(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    bonus: int = 0
    but_coequipier: int = 0          
    but_encaisse: int = 0             
    score: tuple = (0, 0)

    ascii_stade()
    if gameState["ligue"] == "Portugal":
        print("Ligue Europa : Benfica reçoit l'Olympique de Marseille.")
    else:
        print("Le gros match de la saison :", gameState["club"], "contre l'Olympique de Marseille.")

    if gameState["poste"] == "gardien":
        print("Stade plein, 75e minute, 0-0. L'attaquant marseillais part seul au but.")
        print("1 - Vous sortez rapidement")
        print("2 - Vous restez sur votre ligne")
        choix: str = demander_choix("> ", ["1", "2"])
        if choix == "1":
            if duel_poste(gameState, 70):
                print("ARRÊT DÉCISIF ! Le Vélodrome se tait.")
                ajouter_action(gameState, 1)
                note_ok = modifier_note(gameState, +4)
            else:
                print("Il vous contourne et marque.")
                but_encaisse = 1
                note_ok = modifier_note(gameState, -2)
        elif choix == "2":
            print("Sa frappe croisée est trop puissante. 0-1.")
            but_encaisse = 1
            note_ok = modifier_note(gameState, -1)
    else:
        print("Stade plein, ambiance électrique. 75e minute, 0-0, le ballon arrive dans vos pieds à 25 mètres.")
        print("1 - tenter la frappe de loin")
        print("2 - Passe en profondeur pour votre coéquipier")
        print("3 - Vous provoquez le défenseur")
        choix: str = demander_choix("> ", ["1", "2", "3"])
        if choix == "1":
            if gameState["stat_poste"] >= 68:
                print("Une frappe enroulée sous la barre. Le stade explose !")
                bonus = 1
                note_ok = modifier_note(gameState, +3)
            else:
                print("Votre frappe est contrée.")
                note_ok = modifier_note(gameState, -1)
        elif choix == "2":
            print("il rate sa finition !")
            note_ok = modifier_note(gameState, -2)
            but_coequipier = 0
        elif choix == "3":
            if duel_poste(gameState, 70):
                print("Vous éliminez le défenseur et marquez !")
                bonus = 1
                note_ok = modifier_note(gameState, +4)
            else:
                print("Le défenseur vous prend le ballon proprement.")
                note_ok = modifier_note(gameState, -2)

    score = jouer_match(gameState, gameState["club"], "Marseille", 72, bonus)
    if but_coequipier + but_encaisse > 0:
        score = (score[0] + but_coequipier, score[1] + but_encaisse)
        print("grace à vous, le score final est de", score[0], "-", score[1])
    if score[0] > score[1]:
        print("VICTOIRE ! Les journalistes parlent de vous dans tous les journaux.")
        modifier_reputation(gameState, +5)
    elif score[1] == score[1]:
        print("match nul. un match qui va etre vite oublié")
    else:
        print("Défaite. twitter se moquent de vous.")
        modifier_reputation(gameState, -3)
    res = 14

    if note_ok == False:
        res = -1
    return res
