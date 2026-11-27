import copy
from EA_funkce_zakladni import sekvence_boomu

def tah_pocitace(pole,n,xsour,ysour,hrac):
    '''
    funkce, která nechá počítač zahrát tah
    '''
    x,y=xsour,ysour
   
    if pole[x][y][2]==0 or pole[x][y][2]==hrac:
        pole[x][y][0]+=1
        pole[x][y][2]=hrac
        pole=sekvence_boomu(pole,n,x,y)

    return pole


def pred_vybuchem(pole,x,y):
    '''
    funkce, která zkontroluje, zdali je dané políčko před výbuchem
    '''
    vybouchne=False

    if pole[x][y][0]==pole[x][y][1]-1:
        vybouchne=True

    return vybouchne


def obpred_vybuchem(pole,x,y):
    '''
    funkce, která zkontroluje, zdali je dané políčko 2 elektrony před výbuchem
    '''
    obvybouchne=False

    if pole[x][y][0]==pole[x][y][1]-2:
        obvybouchne=True

    return obvybouchne


def mozny_tahy(pole,n,hrac):
    '''
    funkce, která vygeneruje možné tahy hráče pro minimax
    '''
    tahy=[]
    kraje=[0,n-1]
    sousede=[(1,0),(0,1),(-1,0),(0,-1)]

    for x in range(n):
        for y in range(n):
            if pole[x][y][2]==0 or pole[x][y][2]==hrac:
                priorita=zhodnotit_tah(pole,n,x,y,kraje,sousede)
                tahy.append((priorita,(x,y)))
    
    cap=min(len(tahy),3*n) #zahodíme posledních pár tahů s malou prioritou
    tahy.sort(reverse=True,key=lambda x:x[0])

    return [tah for _,tah in tahy[:cap]]


def zhodnotit_tah(pole,n,x,y,kraje,sousede):
    '''
    funkce, která zhodnotí možné tahy hráče pro minimax
    '''
    priorita=0

    if pred_vybuchem(pole,x,y):
        priorita+=100
    
    if (x in kraje) ^ (y in kraje):
        priorita+=10
    
    elif x in kraje and y in kraje:
        priorita+=20
        sousedske_vztahy=0 #počet sousedů (max 2), co mají teď právě 1 elektron
        for a,b in sousede:
            if 0<=x+a<n and 0<=y+b<n and obpred_vybuchem(pole,x+a,y+b):
                sousedske_vztahy+=1
        if sousedske_vztahy==2:
            priorita+=20                

    return priorita


#hráč 1 je uživatel, hráč 2 je počítač
def minimax(pole,n,hloubka,alfa,beta,maximalni_hrac):
    '''
    funkce, která zpracovává samotnou AI minimaxu
    '''
    if pole==False:
        if maximalni_hrac==True:
            return -500,None
        else:
            return 500,None
        
    if hloubka==0:
        stav=0
        for x in range(n):
            for y in range(n):
                if pole[x][y][2]==2:
                    stav+=pole[x][y][0]
                elif pole[x][y][2]==1:
                    stav-=pole[x][y][0]
        return stav,None
    
    if maximalni_hrac:
        maximum=-1000
        spravny_tah=None #tah, který nakonec chceme zahrát
        tahy=mozny_tahy(pole,n,2)
        for x,y in tahy:
            novy_pole=copy.deepcopy(pole)
            novy_pole=tah_pocitace(novy_pole,n,x,y,2)
            hodnota,_=minimax(novy_pole,n,hloubka-1,alfa,beta,False)
            if hodnota>maximum:
                maximum=hodnota
                spravny_tah=(x,y)
            alfa=max(alfa,hodnota)
            if beta<=alfa:
                break

        return maximum,spravny_tah
    
    elif not maximalni_hrac:
        minimum=1000
        spravny_tah=None
        tahy=mozny_tahy(pole,n,1)
        for x,y in tahy:
            novy_pole=copy.deepcopy(pole)
            novy_pole=tah_pocitace(novy_pole,n,x,y,1)
            hodnota,_=minimax(novy_pole,n,hloubka-1,alfa,beta,True)
            if hodnota<minimum:
                minimum=hodnota
                spravny_tah=(x,y)
            beta=min(beta,hodnota)
            if beta<=alfa:
                break
        
        return minimum,spravny_tah