#  affiche "l'infirmerie" quand le joueur se blesse.

def ascii_blessure() -> None:
    print(r"""
          .-------.
          |  +++  |     INFIRMERIE
          |  +++  |
       ___|_______|___
      |   _________   |
      |  |  ~~~~~  |  |   repos forcé...
      |__|_________|__|
         ||       ||
    """)


if __name__ == "__main__":
    ascii_blessure()
