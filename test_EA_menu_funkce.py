import EA_funkce_menu
from colorama import Fore
from unittest.mock  import patch

#sice jsou to jen 2 testy, ale do každé funkce je popořadě doplněno 6 a 8 uživatelských vstupů, tedy je to více testů najednou

def test_vybervelikost(capsys):
    with patch("builtins.input",side_effect=["2","-1","0","53","š","4",""]):
        returned=EA_funkce_menu.vyber_velikost()
        captured=capsys.readouterr()

        assert returned==4
        vypsano="\x1b[31mHodnota musí být v rozmezí 3 až 10\x1b[0m\n\n"+\
                "\x1b[31mHodnota musí být v rozmezí 3 až 10\x1b[0m\n\n"+\
                "\x1b[31mHodnota musí být v rozmezí 3 až 10\x1b[0m\n\n"+\
                "\x1b[31mHodnota musí být v rozmezí 3 až 10\x1b[0m\n\n"+\
                "\x1b[31mZadejte prosím platné číslice\x1b[0m\n\n"+\
                "Zvolená velikost pole: 4\n\n"
        assert vypsano in captured.out

def test_vyberbarvu(capsys):
    with patch("builtins.input",side_effect=["š","0","1","-1","53","rrsawd","1","4",""]):
        barva1,barva2=EA_funkce_menu.vyber_barvu()
        captured=capsys.readouterr()

        assert barva1==Fore.CYAN
        assert barva2==Fore.BLUE
        vypsano="Vyber barvu hráče 1\n"+\
                "1. \x1b[36mTyrkysová\x1b[0m\n"+\
                "2. \x1b[32mZelená\x1b[0m\n"+\
                "3. \x1b[33mŽlutá\x1b[0m\n"+\
                "4. \x1b[34mModrá\x1b[0m\n"+\
                "5. \x1b[35mFialová\x1b[0m\n"+\
                "\x1b[31mZadejte prosím číslo od 1 do 5.\x1b[0m\n\n"+\
                "\x1b[31mZadejte prosím číslo od 1 do 5.\x1b[0m\n\n\n"+\
                "\x1b[36mZvolená barva hráče 1 je: Tyrkysová\x1b[0m\n\n\n"+\
                "Vyber barvu hráče 2\n"+\
                "1. \x1b[36mTyrkysová\x1b[0m\n"+\
                "2. \x1b[32mZelená\x1b[0m\n"+\
                "3. \x1b[33mŽlutá\x1b[0m\n"+\
                "4. \x1b[34mModrá\x1b[0m\n"+\
                "5. \x1b[35mFialová\x1b[0m\n"+\
                "\x1b[31mZadejte prosím číslo od 1 do 5.\x1b[0m\n\n"+\
                "\x1b[31mZadejte prosím číslo od 1 do 5.\x1b[0m\n\n"+\
                "\x1b[31mZadejte prosím číslo od 1 do 5.\x1b[0m\n\n"+\
                "\x1b[31mHráči nesmí mít stejné barvy.\x1b[0m\n\n\n"+\
                "\x1b[34mZvolená barva hráče 2 je: Modrá\x1b[0m\n\n"
        assert vypsano in captured.out

#zbylé funkce podle mě nemá smysl testovat, protože:
#ukaz_pravidla() jen vytiskne několik vět na obrazovku, nepracuje se vstupy uživatele
#play_multiplayer() ani play_singleplayer dost dobře nejde testovat, jen otevřou jiný modul