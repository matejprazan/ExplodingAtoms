'''
Exploding Atoms

Matěj Pražan, 1. ročník oboru Obecná matematika, MFF UK
letní semestr 2023/24
Programování 2 (NMIN112)
'''

import os
from colorama import Fore, Style
from pathlib import Path
from EA_funkce_menu import play_multiplayer, play_singleplayer, ukaz_pravidla, vyber_velikost, vyber_barvu


def cista_obrazovka():
    '''
    funkce, která smaže vše na obrazovce (rozdělné případy pro Windows/Mac)
    '''
    os.system("cls" if os.name == "nt" else "clear")

def main_menu():
    '''
    samotné hlavní menu
    '''
    velikost_pole = 5
    barva1 = Fore.MAGENTA
    barva2 = Fore.GREEN

    while True:
        cista_obrazovka()
        print("         EXPLODING ATOMS")
        print("---------------------------------")
        print("Zadejte:")
        print("1 pro spuštění 1v1 lokální multiplayer")
        print("2 pro spuštění 1vPC singleplayer")
        print("3 pro zobrazení pravidel a ovládání")
        print("4 pro nastavení barev hráčů")
        print("5 pro nastavení velikosti hracího pole")
        print("6 pro vypnutí hry")
        print()
        choice=input("Zadejte volbu (1-6): ")

        cista_obrazovka()
        if choice == "1":
            play_multiplayer(velikost_pole, barva1, barva2)

        elif choice == "2":
            play_singleplayer(velikost_pole, barva1, barva2)

        elif choice == "3":
            ukaz_pravidla()

        elif choice == "4":
            barva1, barva2 = vyber_barvu()

        elif choice == "5":
            velikost_pole = vyber_velikost()

        elif choice == "6":
            break

        else:
            print(Fore.RED + "Neznámý znak, zkuste to prosím znovu" + Style.RESET_ALL)
            print()
            input("Zmáčkněte Enter pro pokračování")



if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    main_menu()