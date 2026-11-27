import os
from colorama import Fore, Style


def play_multiplayer(velikost_pole, barva1, barva2):
    '''
    funkce, která v hlavním menu spustí multiplayer
    '''
    os.system(f"python3 EA_multiplayer.py {velikost_pole} {barva1} {barva2}")


def play_singleplayer(velikost_pole, barva1, barva2):
    '''
    funkce, která v hlavním menu spustí singleplayer
    '''
    os.system(f"python3 EA_singleplayer.py {velikost_pole} {barva1} {barva2}")


def ukaz_pravidla():
    '''
    funkce, která v hlavním menu zobrazí pravidla a ovládání
    '''
    print("""Pravidla a ovládání
    ---------------------------------------------------------------------------------------------
    Po vybrání varianty hry se Vám ukáže herní plán "naplněných" atomů,
    tedy uvidíte kolik elektronů je potřeba k explozi každého z atomů na herním poli.   
    Herní pole bude čtverec, jehož každé políčko představuje jeden atom.
    Defaultně nastavená velikost čtverce je 5x5, dá se však snadno změnit v hlavním menu.
          
    Během hry se hráči střídají v přikládání elektronů ke svým/neutrálním atomům.
    Jakmile však atom má tolik elektronů, jako vidíte na začátku hry
    (to znamená 2 pro rohové atomy, 3 pro atomy na straně a 4 pro středové atomy),
    atom vybouchne a vystřelí jeden elektron každému ze svých sousedů, čímž
    vzroste počet elektronů postřelených atomů o 1 a zároveň budou ony atomy přivlastněny hráči,
    který explozi způsobil. Toto samozřejmě může způsobit řetězovou reakci.
    (veškerá podobnost reálným fyzikálním jevům je čistě náhodná).
            
    Vaším cílem je získat všechny atomy na herním poli, aby druhý hráč nemohl zahrát žádný tah.
    ---------------------------------------------------------------------------------------------
    Místo přiložení elektronu vybíráte číselnými souřadnicemi (nejdřív řádek, pak sloupec).
    Do standardního vstupu tedy zadejte jedno číslo od 1 do n, kde n je velikost pole
    a potvrďte klávesou Enter. Tím vyberete řádek, kam chcete přidat elektron.
    Naprosto analogicky v zápětí vyberete i sloupec.
    ---------------------------------------------------------------------------------------------
    Přeji mnoho úspěchů ve hře.
    ---------------------------------------------------------------------------------------------
    Pro navrácení do hlavního menu stiskněte Enter""")
    input()

def vyber_velikost():
    '''
    funkce, která nechá uživatele vybrat si velikost hracího pole
    '''
    while True:
        try:
            hodnota = int(input("Zadejte požadovanou velikost pole od 3 do 10 \n(při zadání hodnoty 3 bude velikost pole 3x3 atd.):"))
            if 2 < hodnota < 11:
                break
            else:
                print(Fore.RED + "Hodnota musí být v rozmezí 3 až 10" + Style.RESET_ALL)
                print()
        except ValueError:
            print(Fore.RED + "Zadejte prosím platné číslice" + Style.RESET_ALL)
            print()
        
    print(f"Zvolená velikost pole: {hodnota}")
    print()
    input("Pro navrácení do hlavního menu stiskněte Enter")
    return hodnota

def vyber_barvu():
    '''
    funkce, která nechá uživatele vybrat si barvy obou hráčů
    '''
    barvy={
        "1": Fore.CYAN,
        "2": Fore.GREEN,
        "3": Fore.YELLOW,
        "4": Fore.BLUE,
        "5": Fore.MAGENTA
    }
    barvy_slovne={
        "1": "Tyrkysová",
        "2": "Zelená",
        "3": "Žlutá",
        "4": "Modrá",
        "5": "Fialová"
    }
     
    print("Vyber barvu hráče 1")
    print(f"1. {Fore.CYAN}Tyrkysová{Style.RESET_ALL}")
    print(f"2. {Fore.GREEN}Zelená{Style.RESET_ALL}")
    print(f"3. {Fore.YELLOW}Žlutá{Style.RESET_ALL}")
    print(f"4. {Fore.BLUE}Modrá{Style.RESET_ALL}")
    print(f"5. {Fore.MAGENTA}Fialová{Style.RESET_ALL}")
    
   

    while True:
        vyber1 = input("Zadejte číslo své vybrané barvy: ").strip()
        if vyber1 in barvy:
            barva1 = barvy[vyber1]
            break
        else:
            print(Fore.RED + "Zadejte prosím číslo od 1 do 5." + Style.RESET_ALL)
            print()

    print()
    print(barva1 + f"Zvolená barva hráče 1 je: {barvy_slovne[vyber1]}" + Style.RESET_ALL)
    print()
    print()
    print("Vyber barvu hráče 2")
    print(f"1. {Fore.CYAN}Tyrkysová{Style.RESET_ALL}")
    print(f"2. {Fore.GREEN}Zelená{Style.RESET_ALL}")
    print(f"3. {Fore.YELLOW}Žlutá{Style.RESET_ALL}")
    print(f"4. {Fore.BLUE}Modrá{Style.RESET_ALL}")
    print(f"5. {Fore.MAGENTA}Fialová{Style.RESET_ALL}")
    
   

    while True:
        vyber2 = input("Zadejte číslo své vybrané barvy: ").strip()
        if vyber2 in barvy:
            if vyber1 != vyber2:
                barva2 = barvy[vyber2]
                break
            else:
                print(Fore.RED + "Hráči nesmí mít stejné barvy." + Style.RESET_ALL)
                print()
        else:
            print(Fore.RED + "Zadejte prosím číslo od 1 do 5." + Style.RESET_ALL)
            print()

    print()
    print(barva2 + f"Zvolená barva hráče 2 je: {barvy_slovne[vyber2]}" + Style.RESET_ALL)
    print()
    input("Barvy úspěšně nastaveny, pro návrat do hlavního menu stiskněte Enter")
    return barva1, barva2