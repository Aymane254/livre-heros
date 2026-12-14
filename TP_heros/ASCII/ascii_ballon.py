#  affiche un ballon au lancement du jeu (dans le menu).

def ascii_ballon() -> None:
    print(r"""

        _...----.._
     ,:':::::.     `>.
   ,' |:::::;'     |:::.
  /    `'::'       :::::\
 /         _____     `::;\
:         /:::::\      `  :
| ,.     /:::::::\        |
|;:::.   `::::::;'        |
::::::     `::;'      ,.  ;
 \:::'              ,::::/
  \                 \:::/
   `.     ,:.        :;'
     `-.::::::..  _.''
        ```----'''


        """)


if __name__ == "__main__":
    ascii_ballon()