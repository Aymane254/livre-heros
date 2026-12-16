from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, modifier_reputation

# le joueur choisit son rôle dans l'équipe : buteur, leader ou mentor (dictionnaire de rôles).

def page34(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    # chaque rôle est un dictionnaire : son nom et son effet sur la note
    roles: dict = {
        "1": {"nom": "buteur", "effet": 3},
        "2": {"nom": "leader", "effet": 1},
        "3": {"nom": "mentor", "effet": 0},
    }

    print("=== SAISON", gameState["saison"], "à", gameState["club"], "- L'ÂGE DE LA MATURITÉ ===")
    print("À", gameState["age"], "ans, quel joueur voulez-vous être ?")
    print("1 - Le buteur : vous pensez d'abord à vos statistiques")
    print("2 - Le leader : vous tirez l'équipe vers le haut")
    print("3 - Le mentor : vous aidez les jeunes du centre de formation")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    gameState["role"] = roles[choix]["nom"]
    note_ok = modifier_note(gameState, roles[choix]["effet"])
    if choix == "2":
        gameState["capitaine"] = True
        modifier_reputation(gameState, +5)
    elif choix == "3":
        modifier_reputation(gameState, +10)
        print("Un jeune de 17 ans vous appelle « le grand frère ».")
    print("Vous êtes désormais le", gameState["role"], "de l'équipe.")
    res = 35

    if note_ok == False:
        res = -1
    return res
