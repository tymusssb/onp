OPERATORY = ("+", "-", "*", "/")  #operatory xd


def blad(tekst):  #blad
    print(f"Blad: {tekst}")  #komunikat bledu


def podziel_na_elementy(wyr):  #zamiana tekstu na liste licz/operatorow/nawiasow
    elementy, ujemna, i = [], False, 0  # lista, flaga "nastepna liczba ujemna", indeks
    while i < len(wyr):  # po wszystkich znakach
        z = wyr[i]  # aktualny znak
        po_op = not elementy or elementy[-1] in OPERATORY + ("(",)  # poczatek / po operatorze / po "("
        if z == " ":  # spacja
            i += 1  # pomin
            continue  # nastepny znak
        if z.isdigit() or z == ".":  # poczatek liczby
            j = i  # koniec liczby
            while j < len(wyr) and (wyr[j].isdigit() or wyr[j] == "."):  # czytaj cyfry i kropki
                j += 1  # nastepny znak
            t = wyr[i:j]  # tekst liczby
            if t.count(".") > 1 or t == ".":  # za duzo kropek lub sama kropka
                return blad(f"Niepoprawna liczba: {t}")  # blad liczby
            liczba = float(t) if "." in t else int(t)  # float lub int
            elementy.append(-liczba if ujemna else liczba)  # dodaj (ujemna, jesli byl minus)
            ujemna = False  # zeruj flage
            i = j  # przeskocz za liczbe
            continue  # nastepny znak
        if ujemna:  # po minusie cos innego niz liczba
            if z != "(":  # dozwolony tylko nawias
                return blad("Niepoprawne uzycie znaku '-'")  # blad minusa
            elementy += [-1, "*", "("]  # "-(" zamien na "-1 * ("
            ujemna = False  # zeruj flage
        elif z == "-" and po_op:  # minus jako znak liczby
            ujemna = True  # nastepna liczba bedzie ujemna
        elif z in OPERATORY:  # zwykly operator
            if po_op:  # operator w zlym miejscu
                return blad(f"Niepoprawne uzycie operatora '{z}'")  # blad operatora
            elementy.append(z)  # dodaj operator
        elif z == "(":  # nawias otwierajacy
            elementy.append(z)  # dodaj
        elif z == ")":  # nawias zamykajacy
            if po_op:  # pusty nawias lub operator przed ")"
                return blad("Puste nawiasy lub operator przed ')'")  # blad nawiasu
            elementy.append(z)  # dodaj
        else:  # cokolwiek innego
            return blad(f"Nieznany znak: '{z}'")  # blad znaku
        i += 1  # nastepny znak
    if not elementy:  # nic nie wpisano
        return blad("Puste wyrazenie")  # blad pustego wyrazenia
    if ujemna or elementy[-1] in OPERATORY:  # konczy sie operatorem
        return blad("Wyrazenie nie moze konczyc sie operatorem")  # blad konca
    return elementy  # zwroc liste


def onp(elementy):  # zamienia liste na odwrotna notacje polska
    priorytety = {"+": 1, "-": 1, "*": 2, "/": 2}  # priorytety operatorow
    wynik, stos = [], []  # wyjscie i stos operatorow
    for e in elementy:  # po wszystkich elementach
        if isinstance(e, (int, float)):  # liczba
            wynik.append(e)  # od razu na wyjscie
        elif e == "(":  # nawias otwierajacy
            stos.append(e)  # na stos
        elif e == ")":  # nawias zamykajacy
            while stos and stos[-1] != "(":  # do napotkania "("
                wynik.append(stos.pop())  # operatory na wyjscie
            if not stos:  # nie bylo "("
                return blad("Niezgodne nawiasy")  # blad nawiasow
            stos.pop()  # usun "("
        else:  # operator
            while stos and stos[-1] != "(" and priorytety[stos[-1]] >= priorytety[e]:  # wyzszy lub rowny priorytet
                wynik.append(stos.pop())  # na wyjscie
            stos.append(e)  # biezacy operator na stos
    while stos:  # oproznij stos
        if stos[-1] == "(":  # niezamkniety nawias
            return blad("Niezgodne nawiasy")  # blad nawiasow
        wynik.append(stos.pop())  # operator na wyjscie
    return wynik  # zwroc ONP


def oblicz_onp(lista):  # liczy wartosc wyrazenia w ONP
    stos = []  # stos liczb
    for el in lista:  # po elementach ONP
        if isinstance(el, (int, float)):  # liczba
            stos.append(el)  # na stos
            continue  # nastepny element
        if len(stos) < 2:  # brak argumentow
            return blad("Za malo liczb na stosie")  # blad stosu
        b, a = stos.pop(), stos.pop()  # dwa argumenty
        if el == "/" and b == 0:  # dzielenie przez zero
            return blad("Nie mozna dzielic przez zero")  # blad dzielenia
        stos.append(a + b if el == "+" else a - b if el == "-" else a * b if el == "*" else a / b)  # wykonaj dzialanie
    if len(stos) != 1:  # powinna zostac jedna liczba
        return blad("Niepoprawne wyrazenie")  # blad wyrazenia
    return stos[0]  # wynik


print("Kalkulator ONP (wpisz 'koniec', aby zakonczyc)")  # naglowek
print("-" * 45)  # linia

while True:  # petla programu
    wyr = input("Podaj wyrazenie: ").strip()  # pobierz wyrazenie
    if wyr.lower() == "koniec":  # koniec programu
        print("Koniec.")  # pozegnanie
        break  # wyjdz z petli
    tokeny = podziel_na_elementy(wyr)  # tokeny albo None
    postac = tokeny and onp(tokeny)  # ONP albo None (jesli wczesniej blad)
    wynik = postac and oblicz_onp(postac)  # wynik albo None
    if wynik is not None:  # jesli nigdzie nie bylo bledu
        print(f"ONP:   {postac}  -->  {' '.join(str(x) for x in postac)}")  # pokaz ONP
        print(f"Wynik: {wynik}")  # pokaz wynik
    print("-" * 45)  # linia