from EA_funkce_zakladni import vytvor_pole,ukaz_maxima,tisk_pole,tah_hrace
from colorama import Fore,Style
import sys

n=int(sys.argv[1]) if len(sys.argv)>1 else 5 #velikost pole
barva1=str(sys.argv[2]) if len(sys.argv)>1 else Fore.MAGENTA #barva1
barva2=str(sys.argv[3]) if len(sys.argv)>1 else Fore.GREEN #barva2 
#else tady nejsou nutné, ale je to pro případ spuštění modulu samostatně a ne přes hlavní menu

print(f"Zvolili jste si multiplayer na poli o velikosti {n}")
print()

hraci_pole=vytvor_pole(n)

print('Toto jsou počty elektronů, které jednotlivé atomy v poli potřebují, aby bouchly: ')
print()

ukaz_maxima(hraci_pole,n)

while True:
    hraci_pole=tah_hrace(hraci_pole,n,1,barva1,barva2)
    print()
    if hraci_pole==False:
        hrac=1
        break
    tisk_pole(hraci_pole,n,barva1,barva2)

    hraci_pole=tah_hrace(hraci_pole,n,2,barva1,barva2)
    print()
    if hraci_pole==False:
        hrac=2
        break
    tisk_pole(hraci_pole,n,barva1,barva2)

colors={0:Fore.WHITE,1:barva1,2:barva2}
print(f"{colors[hrac]}Gratuluji! Vítězí hráč {hrac}{Style.RESET_ALL}")
print()
input("zmáčkněte Enter pro navrácení do hlavního menu")