import sys
from EA_funkce_zakladni import vytvor_pole, ukaz_maxima, tisk_pole, tah_hrace
from EA_funkce_minimax import minimax, tah_pocitace
from colorama import Fore, Style

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5 #velikost pole
barva1 = str(sys.argv[2]) if len(sys.argv) > 2 else Fore.MAGENTA #barva1
barva2 = str(sys.argv[3]) if len(sys.argv) > 3 else Fore.GREEN #barva2 
#else tady nejsou nutné, ale je to pro případ spuštění modulu samostatně a ne přes hlavní menu

print(f"Zvolili jste si singleplayer na poli o velikosti {n}")
print()

hraci_pole = vytvor_pole(n)

print("Toto jsou počty elektronů, které jednotlivé atomy v poli potřebují, aby bouchly: ")
print()

ukaz_maxima(hraci_pole, n)

while True:
    hraci_pole = tah_hrace(hraci_pole, n, 1, barva1, barva2)
    print()
    if hraci_pole == False:
        hrac = 1
        break
    tisk_pole(hraci_pole, n, barva1, barva2)

    _, tah = minimax(hraci_pole, n, 3, -1000, 1000, True)
    x, y = tah
    hraci_pole = tah_pocitace(hraci_pole, n, x, y, 2)
    print()
    if hraci_pole == False:
        hrac = 2
        break
    tisk_pole(hraci_pole, n, barva1, barva2)


colors = {0:Fore.WHITE, 1:barva1, 2:barva2}
if hrac == 1:
    print(colors[hrac] + "Gratuluji! Vyhráli jste!" + Style.RESET_ALL)

else:
    print(colors[hrac] + "Tentokrát to nevyšlo. Třeba příště!" + Style.RESET_ALL)
    print()
    print(colors[hrac] + f"Jako poslední tah jsem zahrál: {x+1},{y+1}" + Style.RESET_ALL)

print()
print()
input("zmáčkněte Enter pro navrácení do hlavního menu")