from colorama import Fore,Style

def vytvor_pole(n):
    '''
    funkce, která vytvoří a vrátí 3rozměrné hrací pole,
    každé políčko v 2rozměrném poli 3 atributy - akt. počet ([0]) a max. počet ([1]) elektronů,
    a poté buď 0,1,2 -- buď patří nikomu, nebo jednomu z hráčů 1,2 ([2])
    '''
    kraje=[0,n-1]
    hraci_pole=[[[0,0,0] for _ in range(n)] for _ in range(n)]

    for x in range(n):
        for y in range(n):
            if x in kraje and y in kraje:
                hraci_pole[x][y][1]=2
            elif (x in kraje) ^ (y in kraje):
                hraci_pole[x][y][1]=3
            else:
                hraci_pole[x][y][1]=4
    return hraci_pole


def ukaz_maxima(pole,n):
    '''
    funkce, která vytiskne max. počty elektronů všech polí
    '''
    print("    ",end="")
    for slo in range(1,n+1): #tady samotný řádek s čísly sloupců, slo=sloupec
        print(Fore.RED+f"{slo:3}"+Style.RESET_ALL,end=" ")
    print()
    print()
    for rad in range(1,n+1):
        print(Fore.RED+f"{rad:3}"+Style.RESET_ALL,end=" ")  #na začátku číslo řádku, rad=řádek
        for slo in range(1,n+1):
            print(f"{pole[rad-1][slo-1][1]:3}",end=" ")
        print()
        print()
    return


def ukaz_vlastniky(pole,n,barva1,barva2):
    '''
    funkce, která vytiskne aktuálního vlastníka daného pole
    '''
    colors={0:None,1:barva1,2:barva2}
    print("    ",end="")
    for slo in range(1,n+1): #tady samotný řádek se sloupcema
        print(Fore.RED+f"{slo:3}"+Style.RESET_ALL,end=" ")
    print()
    print()
    for x in range(1,n+1):
        print(Fore.RED+f"{x:3}"+Style.RESET_ALL,end=" ")  #na začátku číslo řádku
        for y in range(1,n+1):
            barva=colors[pole[x-1][y-1][2]]
            if barva:
                print(barva+f"{pole[x-1][y-1][2]:3}"+Style.RESET_ALL,end=" ")
            else:
                print(f"{pole[x-1][y-1][2]:3}",end=" ")
        print()
        print()
    return   


def tisk_pole(pole,n,barva1,barva2):
    '''
    funkce, která vytiskne akt. počty elektronů všech polí
    '''
    colors={0:None,1:barva1,2:barva2}
    print("    ",end="")
    for slo in range(1,n+1): #tady samotný řádek se sloupcema
        print(Fore.RED+f"{slo:3}"+Style.RESET_ALL,end=" ")
    print()
    print()
    for x in range(1,n+1):
        print(Fore.RED+f"{x:3}"+Style.RESET_ALL,end=" ")  #na začátku číslo řádku
        for y in range(1,n+1):
            barva=colors[pole[x-1][y-1][2]]
            if barva:
                print(barva+f"{pole[x-1][y-1][0]:3}"+Style.RESET_ALL,end=" ")
            else:
                print(f"{pole[x-1][y-1][0]:3}",end=" ")
        print()
        print()
    return


def ma_bouchnout(pole,x,y):
    '''
    funkce, která zkontroluje, zdali má daný atom bouchnout
    '''
    bouchnuti=False
    if pole[x][y][0]>=pole[x][y][1]:
        bouchnuti=True
    
    return bouchnuti


def boom(pole,n,x,y,fronta):
    '''
    funkce, která nechá daný atom vybouchnout
    '''
    smery=[[1,0],[-1,0],[0,1],[0,-1]]
    pole[x][y][0]-=pole[x][y][1]

    for a,b in smery:
        if x+a<n and x+a>-1 and y+b<n and y+b>-1:
            pole[x+a][y+b][0]+=1
            pole[x+a][y+b][2]=pole[x][y][2]
            fronta.append([x+a,y+b])
    if pole[x][y][0]==0:
        pole[x][y][2]=0
    return pole


def sekvence_boomu(pole,n,xsour,ysour):
    '''
    funkce, která zachází s řetězením bouchání atomů
    '''
    fronta=[[xsour,ysour]]
    boom_count=0
    while fronta:
        x,y=fronta.pop(0)
        if boom_count>(n*n*5):
            pole=False
            break
        elif ma_bouchnout(pole,x,y):
            boom_count+=1
            pole=boom(pole,n,x,y,fronta)
    return pole


def je_to_int(text):
    '''
    funkce, která pošetří, že uživatel zadá číslený vstup
    '''
    while True:
        try:
            hodnota=int(input(text))
            return hodnota
        except ValueError:
            print(Fore.RED+"Zadejte prosím platné číslice"+Style.RESET_ALL)
            print()


def tah_hrace(pole,n,hrac,barva1,barva2):
    '''
    funkce, která nechá hráče zahrát tah
    '''
    colors={1:barva1,2:barva2}
    while True:
        barva=colors[hrac]
        print(barva+f"Hraje hráč {hrac}"+Style.RESET_ALL)
        print("Zadejte pole, kam chcete přidat elektron")
        x=je_to_int("Číslo řádku:")
        y=je_to_int("Číslo sloupce:")

        x-=1 #tady od obou hodnot odečteme 1, abychom mohli používat Pythonní indexy listu (od 0)
        y-=1

        if 0<=x<n and 0<=y<n:
            if pole[x][y][2]==0 or pole[x][y][2]==hrac:
                pole[x][y][0]+=1
                pole[x][y][2]=hrac
                pole=sekvence_boomu(pole,n,x,y)
                break

            elif pole[x][y][2]!=hrac:
                print(Fore.RED+"Nemůžete přidat elektron k jádru druhého hráče"+Style.RESET_ALL)
                print()

        else:
            print(Fore.RED+f"Zadejte prosím hodnoty v intervalu 1-{n} včetně"+Style.RESET_ALL)
            print()
    return pole