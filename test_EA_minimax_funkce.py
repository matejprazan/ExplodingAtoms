import EA_funkce_minimax


def test_tahpocitace1():
    hraci_pole1=[[[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    hraci_pole1_after=[[[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]],
                        [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                        [[0,3,0],[1,4,2],[0,4,0],[0,4,0],[0,3,0]],
                        [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                        [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    assert EA_funkce_minimax.tah_pocitace(hraci_pole1,5,2,1,2)==hraci_pole1_after


def test_tahpocitace2():
    hraci_pole2=[[[1,2,1],[2,3,1],[2,3,1],[1,2,1]],
                [[2,3,2],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    hraci_pole2_after=[[[1,2,2],[1,3,2],[1,3,2],[0,2,0]],
                        [[1,3,2],[2,4,2],[1,4,2],[1,3,2]],
                        [[1,3,2],[0,4,0],[0,4,0],[0,3,0]],
                        [[0,2,0],[0,3,0],[0,3,0],[0,2,0]]]
    
    assert EA_funkce_minimax.tah_pocitace(hraci_pole2,4,1,0,2)==hraci_pole2_after


def test_predvybuchem():
    hraci_pole=[[[1,2,1],[0,3,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[3,4,1],[0,3,0]],
                [[0,3,0],[2,4,2],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,3,0],[1,2,2]]]
    
    assert EA_funkce_minimax.pred_vybuchem(hraci_pole,0,0)==True
    assert EA_funkce_minimax.pred_vybuchem(hraci_pole,4,1)==False
    assert EA_funkce_minimax.pred_vybuchem(hraci_pole,3,1)==False


def test_obpredvybuchem():
    hraci_pole=[[[1,2,1],[0,3,0],[0,3,0],[0,3,0],[0,3,0],[0,2,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[3,4,1],[0,3,0]],
                [[0,3,0],[2,4,2],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,3,0],[0,4,0],[0,4,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,3,0],[0,3,0],[1,2,2]]]
    
    assert EA_funkce_minimax.obpred_vybuchem(hraci_pole,0,0)==False
    assert EA_funkce_minimax.obpred_vybuchem(hraci_pole,4,1)==False
    assert EA_funkce_minimax.obpred_vybuchem(hraci_pole,3,1)==True


def test_moznytahy():
    hraci_pole=[[[1,2,1],[1,3,2],[0,2,0]],
                [[0,3,0],[2,4,1],[1,3,2]],
                [[1,2,2],[1,3,2],[0,2,0]]]
    
    tahy_hrace2=[(2,0),(0,2),(2,2),(0,1),(1,0),(1,2),(2,1)]

    assert EA_funkce_minimax.mozny_tahy(hraci_pole,3,2)==tahy_hrace2


def test_zhodnotittah():
    hraci_pole=[[[1,2,1],[1,3,2],[0,2,0]],
                [[0,3,0],[2,4,1],[1,3,2]],
                [[1,2,2],[1,3,2],[0,2,0]]]
    
    assert EA_funkce_minimax.zhodnotit_tah(hraci_pole,3,2,0,[0,2],[(1,0),(0,1),(-1,0),(0,-1)])==120
    assert EA_funkce_minimax.zhodnotit_tah(hraci_pole,3,2,1,[0,2],[(1,0),(0,1),(-1,0),(0,-1)])==10
    assert EA_funkce_minimax.zhodnotit_tah(hraci_pole,3,2,2,[0,2],[(1,0),(0,1),(-1,0),(0,-1)])==40
    assert EA_funkce_minimax.zhodnotit_tah(hraci_pole,3,1,0,[0,2],[(1,0),(0,1),(-1,0),(0,-1)])==10


def test_minimax1():
    hraci_pole=[[[1,2,2],[1,3,2],[1,2,2]],
                [[2,3,1],[3,4,1],[1,3,2]],
                [[1,2,1],[0,3,0],[1,2,1]]]
    _,spravny_tah=EA_funkce_minimax.minimax(hraci_pole,3,3,-1000,1000,True)
    assert spravny_tah==(0,0)


def test_minimax2():
    hraci_pole=[[[1,2,1],[2,3,1],[2,3,1],[1,2,1]],
                [[0,3,0],[0,4,0],[0,4,0],[2,3,2]],
                [[0,3,0],[0,4,0],[0,4,0],[0,3,0]],
                [[0,2,0],[0,3,0],[0,3,0],[0,2,0]]]
    _,spravny_tah=EA_funkce_minimax.minimax(hraci_pole,4,3,-1000,1000,True)
    assert spravny_tah==(1,3)