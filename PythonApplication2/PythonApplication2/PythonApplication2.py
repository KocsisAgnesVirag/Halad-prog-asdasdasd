#!/usr/bin/python
# -*- coding: iso-8859-15 -*-
import sys
import numpy as np
import timeit
from random import choice
from random import randint

#nem hiszed el, de ha teszel egy entert az elsõ komment elé, akkor syntaxt error-t kapsz.


CURSOR_UP = '\033[1A'
CLEAR = '\x1b[2K'
CLEAR_LINE = CURSOR_UP + CLEAR #youtube videóból vannak szóval nem ai

def torol(x):
    for i in range(0, x):
        print(CLEAR_LINE, end='')


def kockalehel(palya, kocka):

    lehetosegek = {}

    for i in kocka:

        lehetosegek[i] = lehel(palya, i)

        # Ha nincs egyetlen lehetséges szám sem
        if len(lehetosegek[i]) == 0:

            #print('Nincs lehetséges érték:', i)

            return False

    return lehetosegek

def kockakitoltes(kocka, lehetosegek):

    for i in kocka:

        if kocka[i] == 'x':

            for r in lehetosegek[i]:

                if r not in kocka.values():

                    kocka[i] = r

                    if kockakitoltes(kocka, lehetosegek):
                        return True

                    kocka[i] = 'x'

            return False

    return True

def lehel(palya, hely):

    ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    betu = hely[0]
    szam = hely[1]

    for i in range(1, 10):
        ertek = palya[betu + str(i)]

        if ertek in ek:
            ek.remove(ertek)

    for i in 'abcdefghi':
        ertek = palya[i + szam]

        if ertek in ek:
            ek.remove(ertek)

    return ek


def palyakeszites():
    
    kocka1={'a1' :'x','a2':'x','a3':'x', 'b1':'x','b2':'x','b3':'x', 'c1':'x','c2':'x','c3':'x'}
    teljes = False
    ujrageneralas = 0

    while teljes == False:

        ujrageneralas += 1

        # A teljes pálya alaphelyzetbe állítása
        palya = {}

        for i in 'abcdefghi':
            for n in range(1, 10):
                palya[i + str(n)] = 'x'

        # -----------------------------------
        # IDE KERÜL AZ EDDIG ELKÉSZÍTETT KÓD
        #
        # kocka1 generálása
        rszamok  = []
        k1 = []
        ek  = [ 1, 2, 3 ,4, 5 ,6 ,7 ,8 ,9]
        for i in kocka1:
            r=choice(ek)
            rszamok+=str(r)
            #print(ek)
            k1+= str(r)

            kocka1[i] = r
            f=0
            for n in ek:
                if(ek[f]==r):
                    del(ek[f])
                f+=1
        # asor generálása
        asor = {
            'a1': 'x', 'a2': 'x', 'a3': 'x',
            'a4': 'x', 'a5': 'x', 'a6': 'x',
            'a7': 'x', 'a8': 'x', 'a9': 'x'
        }

        ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

        # A már generált számok átvétele
        for i in range(1, 4):
            hely = 'a' + str(i)
            asor[hely] = kocka1[hely]
            ek.remove(kocka1[hely])

        # A maradék hat mezõ véletlenszerû feltöltése
        for i in range(4, 10):
            hely = 'a' + str(i)
            r = choice(ek)
            asor[hely] = r
            ek.remove(r)
        # bsor és csor generálása
        kompatibilis = False
        probalkozas = 0
        bsor = {
            'b1': 'x', 'b2': 'x', 'b3': 'x',
            'b4': 'x', 'b5': 'x', 'b6': 'x',
            'b7': 'x', 'b8': 'x', 'b9': 'x'
        }

        csor = {
            'c1': 'x', 'c2': 'x', 'c3': 'x',
            'c4': 'x', 'c5': 'x', 'c6': 'x',
            'c7': 'x', 'c8': 'x', 'c9': 'x'
        }

        while kompatibilis == False:

            probalkozas += 1

            # bsor generálása
            ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

            for i in range(1, 4):
                hely = 'b' + str(i)
                bsor[hely] = kocka1[hely]
                ek.remove(kocka1[hely])

            for i in range(4, 10):
                hely = 'b' + str(i)
                r = choice(ek)
                bsor[hely] = r
                ek.remove(r)

            # csor generálása
            ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

            for i in range(1, 4):
                hely = 'c' + str(i)
                csor[hely] = kocka1[hely]
                ek.remove(kocka1[hely])

            for i in range(4, 10):
                hely = 'c' + str(i)
                r = choice(ek)
                csor[hely] = r
                ek.remove(r)

            # Második és harmadik kocka összeállítása
            kocka2 = []
            kocka3 = []

            for i in range(4, 7):
                kocka2.append(asor['a' + str(i)])
                kocka2.append(bsor['b' + str(i)])
                kocka2.append(csor['c' + str(i)])

            for i in range(7, 10):
                kocka3.append(asor['a' + str(i)])
                kocka3.append(bsor['b' + str(i)])
                kocka3.append(csor['c' + str(i)])

            # Ismétlõdõ számok ellenõrzése
            if len(set(kocka2)) == 9 and len(set(kocka3)) == 9:
                kompatibilis = True

#print("Sikeres generálás!")
#print("Próbálkozások száma:", probalkozas)

#print(asor)
#print(bsor)
#print(csor) # eddig a legrövidebb próbálkozás 2 volt, a leghosszabb 600

        # osz1 generálása
        
        osz1 = {
            'a1': 'x', 'b1': 'x', 'c1': 'x',
            'd1': 'x', 'e1': 'x', 'f1': 'x',
            'g1': 'x', 'h1': 'x', 'i1': 'x'
        }

        osz2 = {
            'a2': 'x', 'b2': 'x', 'c2': 'x',
            'd2': 'x', 'e2': 'x', 'f2': 'x',
            'g2': 'x', 'h2': 'x', 'i2': 'x'
        }

        osz3 = {
            'a3': 'x', 'b3': 'x', 'c3': 'x',
            'd3': 'x', 'e3': 'x', 'f3': 'x',
            'g3': 'x', 'h3': 'x', 'i3': 'x'
        }

        for i in 'abc':
            osz1[i + '1'] = kocka1[i + '1']
            osz2[i + '2'] = kocka1[i + '2']
            osz3[i + '3'] = kocka1[i + '3']
    
        ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# A már generált számok eltávolítása
        for i in 'abc':
            ek.remove(osz1[i + '1'])

# A maradék hat mezõ véletlenszerû feltöltése
        for i in 'defghi':
            r = choice(ek)
            osz1[i + '1'] = r
            ek.remove(r)

        #print(osz1)

        # osz2 és osz3 generálása
        
        kompatibilis = False
        probalkozas = 0

        while kompatibilis == False:

            probalkozas += 1

            # osz2 generálása
            ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

            for i in 'abc':
                hely = i + '2'
                osz2[hely] = kocka1[hely]
                ek.remove(kocka1[hely])

            for i in 'defghi':
                hely = i + '2'
                r = choice(ek)
                osz2[hely] = r
                ek.remove(r)

            # osz3 generálása
            ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

            for i in 'abc':
                hely = i + '3'
                osz3[hely] = kocka1[hely]
                ek.remove(kocka1[hely])

            for i in 'defghi':
                hely = i + '3'
                r = choice(ek)
                osz3[hely] = r
                ek.remove(r)

            # A két új kocka összeállítása
            kocka4 = []
            kocka5 = []

            for i in 'def':
                kocka4.append(osz1[i + '1'])
                kocka4.append(osz2[i + '2'])
                kocka4.append(osz3[i + '3'])

            for i in 'ghi':
                kocka5.append(osz1[i + '1'])
                kocka5.append(osz2[i + '2'])
                kocka5.append(osz3[i + '3'])

            # Ismétlõdõ számok ellenõrzése
            if len(set(kocka4)) == 9 and len(set(kocka5)) == 9:
                kompatibilis = True

        #print("Sikeres generálás!")
        #print("Próbálkozások száma:", probalkozas)

        #print(osz1)
        #print(osz2)
        #print(osz3) #legkissebb :4 legnagyobb: 912
        # -----------------------------------

        palya.update(asor)
        palya.update(bsor)
        palya.update(csor)

        palya.update(osz1)
        palya.update(osz2)
        palya.update(osz3)

        # A maradék négy kocka alaphelyzete

        kocka6 = {
            'd4': 'x', 'd5': 'x', 'd6': 'x',
            'e4': 'x', 'e5': 'x', 'e6': 'x',
            'f4': 'x', 'f5': 'x', 'f6': 'x'
        }

        kocka7 = {
            'g4': 'x', 'g5': 'x', 'g6': 'x',
            'h4': 'x', 'h5': 'x', 'h6': 'x',
            'i4': 'x', 'i5': 'x', 'i6': 'x'
        }

        kocka8 = {
            'd7': 'x', 'd8': 'x', 'd9': 'x',
            'e7': 'x', 'e8': 'x', 'e9': 'x',
            'f7': 'x', 'f8': 'x', 'f9': 'x'
        }

        kocka9 = {
            'g7': 'x', 'g8': 'x', 'g9': 'x',
            'h7': 'x', 'h8': 'x', 'h9': 'x',
            'i7': 'x', 'i8': 'x', 'i9': 'x'
        }

        kockak = [kocka6, kocka7, kocka8, kocka9]

        sikeres = True

        for kocka in kockak:

            lehetosegek = kockalehel(palya, kocka)

            if lehetosegek == False:

                sikeres = False
                break

            if kockakitoltes(kocka, lehetosegek) == False:

                sikeres = False
                break

            palya.update(kocka)

        if sikeres == False:

            #print('Sikertelen pálya, újragenerálás...')
            continue

        teljes = True

    #print('Sikeres pályagenerálás!')
    #print('Generálási próbálkozások:', ujrageneralas) # legkissebb: 1 legnagyobb: 13

    return palya


def palyakiir(a):
    abc= 'abcdefghi'
    print('    a   b   c   d   e   f   g   h   i\n   ___________________________________ \n', end='')


    for i in range(1,10):
        if(i==4):
            print('  |-----------------------------------|')
        if(i==7):
            print('  |-----------------------------------|')
        print(str(i)+" |", end='')
        for n in abc:
            print(' ',end='')
            print(a[n+str(i)], end='')
            if(n=='c' or n=='f'):
                print('\u001b[1m |\u001b[0m',end='')
            else:
                print(' |',end='')
        print()
    
    print('   ___________________________________ \n', end='')


def lehel2(palya, hely):

    ek = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    abc = 'abcdefghi'

    betu = hely[0]
    szam = int(hely[1])

    # Oszlop ellenõrzése
    for i in range(1, 10):

        ertek = palya[betu + str(i)]

        if ertek in ek:
            ek.remove(ertek)

    # Sor ellenõrzése
    for i in abc:

        ertek = palya[i + str(szam)]

        if ertek in ek:
            ek.remove(ertek)

    # A 3x3-as kocka kezdõpozíciója
    oszlopkezdet = (abc.index(betu) // 3) * 3
    sorkezdet = ((szam - 1) // 3) * 3 + 1

    # Kocka ellenõrzése
    for i in abc[oszlopkezdet:oszlopkezdet + 3]:

        for n in range(sorkezdet, sorkezdet + 3):

            ertek = palya[i + str(n)]

            if ertek in ek:
                ek.remove(ertek)

    return ek

def tartomanyok():

    sorok = []
    oszlopok = []
    kockak = []

    # 9 vízszintes sor
    for i in range(1, 10):

        sor = []

        for n in 'abcdefghi':
            sor.append(n + str(i))

        sorok.append(sor)

    # 9 függõleges oszlop
    for i in 'abcdefghi':

        oszlop = []
        for n in range(1, 10):
            oszlop.append(i + str(n))

        oszlopok.append(oszlop)

    # 9 darab 3x3-as kocka
    for betuk in ['abc', 'def', 'ghi']:

        for kezdet in [1, 4, 7]:

            kocka = []

            for i in betuk:

                for n in range(kezdet, kezdet + 3):
                    kocka.append(i + str(n))

            kockak.append(kocka)

    return sorok, oszlopok, kockak

def palyalehel(palya):

    lehetosegek = {}

    for i in palya:

        if palya[i] == '-':

            lehetosegek[i] = lehel2(palya, i)

    return lehetosegek




def szabaly1(lehetosegek):

    for i in lehetosegek:

        if len(lehetosegek[i]) == 1:

            return i, lehetosegek[i][0]

    return None

def szabaly2(lehetosegek):

    sorok, oszlopok, kockak = tartomanyok()

    tart = sorok + oszlopok + kockak

    for egyseg in tart:

        for szam in range(1, 10):

            helyek = []

            for i in egyseg:

                if i in lehetosegek:

                    if szam in lehetosegek[i]:
                        helyek.append(i)

            if len(helyek) == 1:

                return helyek[0], szam

    return None

def szabaly3(lehetosegek):

    sorok, oszlopok, kockak = tartomanyok()

    valtozas = False

    for kocka in kockak:

        for szam in range(1, 10):

            helyek = []

            # A szám lehetséges helyei a kockában
            for i in kocka:

                if i in lehetosegek:

                    if szam in lehetosegek[i]:
                        helyek.append(i)

            if len(helyek) in [2, 3]:

                betuk = set()
                sorszamok = set()

                for i in helyek:

                    betuk.add(i[0])
                    sorszamok.add(i[1])

                # Azonos oszlopban vannak
                if len(betuk) == 1:

                    for i in lehetosegek:

                        if i not in kocka:

                            if i[0] == helyek[0][0]:

                                if szam in lehetosegek[i]:

                                    lehetosegek[i].remove(szam)
                                    valtozas = True

                # Azonos sorban vannak
                if len(sorszamok) == 1:

                    for i in lehetosegek:

                        if i not in kocka:

                            if i[1] == helyek[0][1]:

                                if szam in lehetosegek[i]:

                                    lehetosegek[i].remove(szam)
                                    valtozas = True

    return valtozas

def szabaly4(lehetosegek):

    sorok, oszlopok, kockak = tartomanyok()

    valtozas = False

    for egyseg in sorok + oszlopok:

        for szam in range(1, 10):

            helyek = []

            for i in egyseg:

                if i in lehetosegek:

                    if szam in lehetosegek[i]:
                        helyek.append(i)

            if len(helyek) in [2, 3]:

                for kocka in kockak:

                    if all(i in kocka for i in helyek):

                        for i in kocka:

                            if i not in egyseg:

                                if i in lehetosegek:

                                    if szam in lehetosegek[i]:

                                        lehetosegek[i].remove(szam)
                                        valtozas = True

    return valtozas

def logikaimegoldas(palya):

    proba = palya.copy()

    while '-' in proba.values():

        lehetosegek = palyalehel(proba)

        lepes = None

        while True:

            # Ellentmondás ellenõrzése
            for i in lehetosegek:

                if len(lehetosegek[i]) == 0:
                    return False

            # Elsõ szabály
            lepes = szabaly1(lehetosegek)

            if lepes is not None:
                break

            # Második szabály
            lepes = szabaly2(lehetosegek)

            if lepes is not None:
                break

            # Harmadik és negyedik szabály
            valtozas1 = szabaly3(lehetosegek)
            valtozas2 = szabaly4(lehetosegek)

            # Ha egyik szabály sem segít
            if valtozas1 == False and valtozas2 == False:

                return False

        # A biztosan meghatározott szám behelyezése
        hely, szam = lepes

        proba[hely] = szam

    return proba

def palyaritkitas(palya, darab):

    palyameg = palya.copy()

    helyek = list(palya.keys())

    eltavolitott = 0

    while eltavolitott < darab and len(helyek) > 0:

        # Véletlenszerû mezõ kiválasztása
        hely = choice(helyek)

        helyek.remove(hely)

        # Eredeti szám mentése
        ertek = palya[hely]

        # Szám ideiglenes eltávolítása
        palya[hely] = '-'

        # Logikai megoldhatóság ellenõrzése
        megoldas = logikaimegoldas(palya)

        if megoldas == palyameg:

            eltavolitott += 1

        else:

            # Sikertelen esetben a szám visszahelyezése
            palya[hely] = ertek

    #print('Eltávolított számok:', eltavolitott)
    #print('Megmaradt számok:', 81 - eltavolitott)

    return palya

def ujjatek():

    nehezseg = 0

    while (nehezseg < 5 or nehezseg > 50):

        print('Milyen nehézségû pályát szeretnél? (5-50)')

        try:
            nehezseg = int(input())
        except ValueError:
            print('Egész számot adj meg!')

    torol(12)

    palya = palyakeszites()
    palyameg = palya.copy()
    palya = palyaritkitas(palya, nehezseg)

    szamlalo = 0

    # A ténylegesen eltávolított számok mennyisége
    nehezseg = list(palya.values()).count('-')

    return palya, palyameg, nehezseg, szamlalo




# funciók utáni rész

#egy szótár a tárolt értékek
palya={'a1': 'x','a2': 'x','a3': 'x','a4': 'x','a5': 'x','a6': 'x','a7': 'x','a8': 'x','a9': 'x','b1': 'x','b2': 'x','b3': 'x','b4': 'x','b5': 'x','b6': 'x','b7': 'x','b8': 'x','b9': 'x','c1': 'x','c2': 'x','c3': 'x','c4': 'x','c5': 'x','c6': 'x','c7': 'x','c8': 'x','c9': 'x','d1': 'x','d2': 'x','d3': 'x','d4': 'x','d5': 'x','d6': 'x','d7': 'x','d8': 'x','d9': 'x','e1': 'x','e2': 'x','e3': 'x','e4': 'x','e5': 'x','e6': 'x','e7': 'x','e8': 'x','e9': 'x','f1': 'x','f2': 'x','f3': 'x','f4': 'x','f5': 'x','f6': 'x','f7': 'x','f8': 'x','f9': 'x','g1': 'x','g2': 'x','g3': 'x','g4': 'x','g5': 'x','g6': 'x','g7': 'x','g8': 'x','g9': 'x','h1': 'x','h2': 'x','h3': 'x','h4': 'x','h5': 'x','h6': 'x','h7': 'x','h8': 'x','h9': 'x','i1': 'x','i2': 'x','i3': 'x','i4': 'x','i5': 'x','i6': 'x','i7': 'x','i8': 'x','i9': 'x'}


#hello
print("\tÜdvözöllek a konzol ablakos sudokuban!\n\nHa nem ismernéd a szabályokat akkor ezeket kell figyelned:\nEgy sorban, oszlopban és a vastag vonnallal jelölt 3x3-mas négyzetben csak egyszer szerepelhet egy szám.\n\nEgy számot a négyzet kódja alapján írhatsz be (mint a sakk táblán). \nPéldául a1 négyzetbe 5-öst akarsz írni akkor 'a1 5'-t írsz.(átlátható)\n\nHa elakadsz írhatsz 't'-t tippért, ha újat akarsz kezdeni akkor 'u'-t.")


nehezseg = 0
while (nehezseg < 4 or nehezseg > 51):
    print("milyen nehézségû pályát szertnél?(5-50)")
    try:
        nehezseg = int(input())
    except ValueError:
        print('Egész számot adj meg!')
    

torol(12)
palya = palyakeszites()
palyameg = palya.copy()
palya = palyaritkitas(palya, nehezseg)

palyakiir(palya)


szamlalo =0;
while (szamlalo!=nehezseg):
    # Execute your code here
    beir = input('a hely és szám: ').strip().lower()
   
     
    torol(20)
    
    # Tipp kérése
    if (beir == 't'):

        ureshelyek = []

        for i in palya:

            if palya[i] == '-':
                ureshelyek.append(i)

        if len(ureshelyek) > 0:

            hely = choice(ureshelyek)

            palya[hely] = palyameg[hely]

            szamlalo = szamlalo + 1

            print('Tipp:', hely, '=', palya[hely])
            palyakiir(palya)

    # Új játék indítása
    elif (beir == 'u'):

        palya, palyameg, nehezseg, szamlalo = ujjatek()

        print('Új Sudoku generálva!')
        
        palyakiir(palya)

    # Hagyományos számbeírás
    else:

        ert = beir.split()

        if len(ert) != 2:

            print('Hibás bevitel! Példa: a1 5')

        else:

            hely = ert[0]
            szam = ert[1]

            if hely not in palya:

                print('Nem létezõ mezõ!')
                palyakiir(palya)

            elif len(szam) != 1 or szam not in '123456789':

                print('Érvénytelen szám!')
                palyakiir(palya)

            elif palya[hely] != '-':

                print('Ez a mezõ már ki van töltve!')
                palyakiir(palya)

            elif (palyameg[hely] == int(szam)):

                print('hell yea')

                palya[hely] = int(szam)

                szamlalo = szamlalo + 1
                
                palyakiir(palya)

            else:

                print('hell nah')
                    
                palyakiir(palya)

torol(20)
print("gratulálok nyertél!")

palyakiir(palya)


