from ASCII.ascii_blessure import ascii_blessure
from OUTILS.football import enregistrer_saison, ajouter_trophee, ajouter_action, chance

#   le joueur continue au plus haut niveau, avec un risque de blessure qui augmente avec l'âge et les anciennes blessures.


def page39(gameState: dict) -> int:
    res: int = -2
    risque: int = 20 + gameState["blessures"] * 15 + (gameState["age"] - 30) * 5

    print("Vous continuez à", gameState["club"], "malgré l'âge. Risque de blessure grave :", risque, "%")
    if chance(risque):
        ascii_blessure()
        print("Rupture du tendon d'Achille à", gameState["age"], "ans.")
        print("Les médecins sont formels : votre carrière est terminée.")
        res = -1
    else:
        print("Votre corps tient bon ! Vous jouez une dernière saison incroyable.")
        gameState["matchs_saison"] = 30
        ajouter_action(gameState, gameState["stat_poste"] // 6)
        ajouter_trophee(gameState, "Joueur de la saison à " + str(gameState["age"]) + " ans")
        enregistrer_saison(gameState)
        res = 41

    return res
