import EA_funkce_zakladni
from colorama import Fore
from unittest.mock import patch


def test_vytvorpole():
    hraci_pole=[[[0,2,0],[0,3,0],[0,3,0],[0,2,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    returned=EA_funkce_zakladni.vytvor_pole(4)
    
    assert returned==hraci_pole


def test_ukazmaxima(capsys):
    hraci_pole=[[[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    returned=EA_funkce_zakladni.ukaz_maxima(hraci_pole,5)
    captured=capsys.readouterr()
    
    assert returned==None
    vypsano="    \x1b[31m  1\x1b[0m \x1b[31m  2\x1b[0m \x1b[31m  3\x1b[0m \x1b[31m  4\x1b[0m \x1b[31m  5\x1b[0m \n\n"+\
            "\x1b[31m  1\x1b[0m   2   3   3   3   2 \n\n"+\
            "\x1b[31m  2\x1b[0m   3   4   4   4   3 \n\n"+\
            "\x1b[31m  3\x1b[0m   3   4   4   4   3 \n\n"+\
            "\x1b[31m  4\x1b[0m   3   4   4   4   3 \n\n"+\
            "\x1b[31m  5\x1b[0m   2   3   3   3   2 \n\n"
    assert vypsano in captured.out


def test_ukazvlastniky(capsys):
    hraci_pole=[[[1,2,1],[0,3,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[3,4,1],[0,3,0]],
                [[0,3,0],[2,4,2],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,3,0],[1,2,2]]]
    
    returned=EA_funkce_zakladni.ukaz_vlastniky(hraci_pole,6,Fore.GREEN,Fore.MAGENTA)
    captured=capsys.readouterr()

    assert returned==None
    vypsano="    \x1b[31m  1\x1b[0m \x1b[31m  2\x1b[0m \x1b[31m  3\x1b[0m \x1b[31m  4\x1b[0m \x1b[31m  5\x1b[0m \x1b[31m  6\x1b[0m \n\n"+\
            "\x1b[31m  1\x1b[0m \x1b[32m  1\x1b[0m   0   0   0   0   0 \n\n"+\
            "\x1b[31m  2\x1b[0m   0   0   0   0   0   0 \n\n"+\
            "\x1b[31m  3\x1b[0m   0   0   0   0 \x1b[32m  1\x1b[0m   0 \n\n"+\
            "\x1b[31m  4\x1b[0m   0 \x1b[35m  2\x1b[0m   0   0   0   0 \n\n"+\
            "\x1b[31m  5\x1b[0m   0   0   0   0   0   0 \n\n"+\
            "\x1b[31m  6\x1b[0m   0   0   0   0   0 \x1b[35m  2\x1b[0m \n\n"
 
    assert vypsano in captured.out


def test_tiskpole(capsys):
    hraci_pole=[[[1,2,2],[2,3,2],[1,2,1]],[[1,3,1],[1,4,1],[2,3,1]],[[1,2,2],[2,3,2],[0,2,0]]]

    returned=EA_funkce_zakladni.tisk_pole(hraci_pole,3,Fore.BLUE,Fore.YELLOW)
    captured=capsys.readouterr()

    assert returned==None
    vypsano="    \x1b[31m  1\x1b[0m \x1b[31m  2\x1b[0m \x1b[31m  3\x1b[0m \n\n"+\
            "\x1b[31m  1\x1b[0m \x1b[33m  1\x1b[0m \x1b[33m  2\x1b[0m \x1b[34m  1\x1b[0m \n\n"+\
            "\x1b[31m  2\x1b[0m \x1b[34m  1\x1b[0m \x1b[34m  1\x1b[0m \x1b[34m  2\x1b[0m \n\n"+\
            "\x1b[31m  3\x1b[0m \x1b[33m  1\x1b[0m \x1b[33m  2\x1b[0m   0 \n\n"
    assert vypsano in captured.out


def test_mabouchnout():
    hraci_pole=[[[2,2,1],[1,3,1],[0,3,0],[0,3,0],[0,2,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    assert EA_funkce_zakladni.ma_bouchnout(hraci_pole,0,0)==True
    assert EA_funkce_zakladni.ma_bouchnout(hraci_pole,0,1)==False
    assert EA_funkce_zakladni.ma_bouchnout(hraci_pole,4,4)==False


def test_boom():
    hraci_pole=[[[1,2,2],[0,3,0],[1,3,1],[0,2,0]],
                [[0,3,0],[5,4,1],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    hraci_pole_after=[  [[1,2,2],[1,3,1],[1,3,1],[0,2,0]],
                        [[1,3,1],[1,4,1],[1,4,1],[0,3,0]],
                        [[0,3,0],[1,4,1],[0,4,0],[0,3,0]],
                        [[0,2,0],[0,3,0],[0,3,0],[0,2,0]]]

    assert EA_funkce_zakladni.boom(hraci_pole,4,1,1,[])==hraci_pole_after


def test_sekvenceboomu1():
    hraci_pole1=[[[2,2,1],[2,3,1],[2,3,1],[2,3,1],[1,2,1]],
                [[2,3,2],[3,4,2],[3,4,2],[3,4,2],[2,3,1]],
                [[2,3,1],[3,4,1],[3,4,1],[3,4,1],[2,3,1]],
                [[2,3,2],[3,4,2],[3,4,2],[3,4,2],[2,3,1]],
                [[1,2,1],[2,3,1],[2,3,1],[2,3,1],[0,2,0]]]
    
    assert EA_funkce_zakladni.sekvence_boomu(hraci_pole1,5,0,0)==False

def test_sekvenceboomu2():
    hraci_pole2=[[[2,2,1],[2,3,1],[0,3,0],[0,3,0],[0,2,0]],
                [[1,3,2],[3,4,2],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    hraci_pole2_after=[[[0,2,0],[2,3,1],[1,3,1],[0,3,0],[0,2,0]],
                [[1,3,1],[1,4,1],[1,4,1],[0,4,0],[0,3,0]],
                [[1,3,1],[1,4,1],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    assert EA_funkce_zakladni.sekvence_boomu(hraci_pole2,5,0,0)==hraci_pole2_after


def test_jetoint(capsys):
    with patch("builtins.input",side_effect=["ř","balabalb","()","54"]):
        hodnota=EA_funkce_zakladni.je_to_int("s")
        captured=capsys.readouterr()

        assert hodnota==54
        vypsano="\x1b[31mZadejte prosím platné číslice\x1b[0m\n\n"+\
                "\x1b[31mZadejte prosím platné číslice\x1b[0m\n\n"+\
                "\x1b[31mZadejte prosím platné číslice\x1b[0m\n\n"
        assert vypsano in captured.out


def test_tahhrace1(capsys):
    with patch("builtins.input",side_effect=["57","š","4","23","23","3","2","1","5"]):
        hraci_pole1=[[[1,2,1],[2,3,1],[0,3,0],[0,3,0],[0,2,0]],
                    [[1,3,2],[3,4,2],[0,4,0],[0,4,0],[0,3,0]],
                    [[0,3,0],[1,4,2],[0,4,0],[0,4,0],[0,3,0]],
                    [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                    [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
        
        hraci_pole1_after=[[[1,2,1],[2,3,1],[0,3,0],[0,3,0],[1,2,1]],
                        [[1,3,2],[3,4,2],[0,4,0],[0,4,0],[0,3,0]],
                        [[0,3,0],[1,4,2],[0,4,0],[0,4,0],[0,3,0]],
                        [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                        [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
        
        nove_pole=EA_funkce_zakladni.tah_hrace(hraci_pole1,5,1,Fore.CYAN,Fore.YELLOW)
        captured=capsys.readouterr()

        assert nove_pole==hraci_pole1_after
        vypsano="\x1b[36mHraje hráč 1\x1b[0m\n"+\
                "Zadejte pole, kam chcete přidat elektron\n"+\
                "\x1b[31mZadejte prosím platné číslice\x1b[0m\n\n"+\
                "\x1b[31mZadejte prosím hodnoty v intervalu 1-5 včetně\x1b[0m\n\n"+\
                "\x1b[36mHraje hráč 1\x1b[0m\n"+\
                "Zadejte pole, kam chcete přidat elektron\n"+\
                "\x1b[31mZadejte prosím hodnoty v intervalu 1-5 včetně\x1b[0m\n\n"+\
                "\x1b[36mHraje hráč 1\x1b[0m\n"+\
                "Zadejte pole, kam chcete přidat elektron\n"+\
                "\x1b[31mNemůžete přidat elektron k jádru druhého hráče\x1b[0m\n\n"+\
                "\x1b[36mHraje hráč 1\x1b[0m\n"+\
                "Zadejte pole, kam chcete přidat elektron\n"
        assert vypsano in captured.out

def test_tahhrace2():
    with patch("builtins.input",side_effect=["1","1"]):
        hraci_pole2=[[[1,2,1],[2,3,1],[2,3,1],[2,3,1],[1,2,1]],
                    [[2,3,2],[3,4,2],[3,4,2],[3,4,2],[2,3,1]],
                    [[2,3,1],[3,4,1],[3,4,1],[3,4,1],[2,3,1]],
                    [[2,3,2],[3,4,2],[3,4,2],[3,4,2],[2,3,1]],
                    [[1,2,1],[2,3,1],[2,3,1],[2,3,1],[0,2,0]]]
        
        assert EA_funkce_zakladni.tah_hrace(hraci_pole2,5,1,Fore.CYAN,Fore.YELLOW)==False
     