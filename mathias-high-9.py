import unicodedata


def normalize_input(text):
    text = " ".join(text.casefold().split())
    return "".join(
        character
        for character in unicodedata.normalize("NFD", text)
        if not unicodedata.combining(character)
    )


show_intro = True

while True:
    if show_intro:
        print("============================================")
        print("")
        print("Ai ajuns într-o cameră încuiată din Muzeul Timpului.")
        print("În fața ta sunt trei uși:")
        print("una duce spre un oraș scufundat,")
        print("alta spre un atelier ascuns sub un vulcan,")
        print("iar ultima duce în următoarea cameră a muzeului.")
        print("Fiecare ușă are un simbol misterios.")
    print("")
    print("Pe ușa din dreapta este simbolul unei flăcări,")
    print("pe cea din stânga este o ancoră,")
    print("iar pe ușa din mijloc este o clepsidră.")
    print("Alege o ușă cu grijă: simbolurile pot fi înșelătoare!")
    print("Pentru ușa din stânga scrie 1.")
    print("Pentru ușa din dreapta scrie 2.")
    print("Pentru ușa din mijloc scrie 3.")
    print("")
    if show_intro:
        print("============================================")
        show_intro = False

    alegere = normalize_input(input("Ce ușă alegi? "))

    if alegere == "1":
        print("Ai ales ușa din stânga și ai ajuns într-un oraș scufundat.")
        print("Un căpitan de submarin te poate duce înapoi la muzeu.")
        print("Călătoria costă 47 de dolari pe kilometru, iar distanța este de 86 de kilometri.")
        cost_transport = 47 * 86
        transport = normalize_input(input("Cât te costă transportul? ")).replace(" ", "")
        if transport == "$" + str(cost_transport):
            print("Ai plătit corect. Căpitanul te-a dus înapoi la camera cu uși.")
            continue
        else:
            print("Ai plătit greșit. Căpitanul te-a lăsat în orașul scufundat.")
            print("Ai pierdut jocul.")
            break
    elif alegere == "2":
        print("Ai ales ușa din dreapta și ai ajuns într-un atelier subteran.")
        print("Un inventator te poate ajuta să ieși.")
        print("Pentru fiecare minut de lucru, cere 17 cristale.")
        print("Spune că va avea nevoie de 23 de minute.")
        cost_pietre = 17 * 23
        pietre = normalize_input(input("Câte cristale trebuie să-i dai inventatorului? ")).replace(" ", "")
        if int(pietre) == cost_pietre:
            print("Ai dat numărul corect de cristale.")
            print("Inventatorul te-a dus înapoi la camera cu uși.")
            continue
        else:
            print("Ai dat un număr greșit de cristale.")
            print("Inventatorul te-a lăsat în atelier.")
            print("Ai pierdut jocul.")
            break
    elif alegere == "3":
        print("Ai ales ușa din mijloc și ai ajuns în următoarea cameră.")
        print("Felicitări! Mai trebuie să răspunzi la o întrebare pentru a câștiga.")
        raspuns = normalize_input(input("Care este numărul atomic al wolframului? "))
        if raspuns == normalize_input("74"):
            print("Felicitări, ai răspuns corect și ai câștigat jocul!")
            break
        else:
            print("Ai răspuns greșit. Ai pierdut jocul.")
            print("Răspunsul corect este 74.")
            break
