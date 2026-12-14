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
        print("Ai intrat in camera urmatoare.")
        print("Podeaua este acoperita cu un covor.")
        print("Cand ai tras covorul s-a dovedit a fi un portal.")
        print("Ai fost neatent si ai picat in portal, care te-a dus pe o statie spatiala.")
        
        print("")
        print("Ai ajuns la o stație spațială abandonată.")
        print("În fața ta sunt trei coridoare:")
        print("Unul duce spre planeta de gheață,")
        print("altul spre planeta vulcanică,")
        print("iar ultimul duce spre nava de comandă.")
        print("Pe fiecare coridor este un simbol.")
        print("============================================")
        show_intro = False

    print("")
    print("În dreapta este un simbol al focului,")
    print("în stânga este o clepsidră,")
    print("iar pe coridorul din mijloc este un fulg de nea.")
    print("Alege un coridor cu grijă!")
    print("Pentru coridorul din stânga, scrie 1.")
    print("Pentru coridorul din dreapta, scrie 2.")
    print("Pentru coridorul din mijloc, scrie 3.")
    print("")

    alegere = normalize_input(input("Ce coridor alegi? "))
    puncte = 0 
    if alegere == "1":
       print("Ai ales coridorul din stanga și ai ajuns la nava de comandă.")
        print("Felicitări! Mai ai de răspuns la o singură întrebare.")
        raspuns = normalize_input(
            input("Care planetă este cunoscută drept Planeta Roșie? ")
        )

        if raspuns == normalize_input("Marte"):
            print("Felicitări, ai răspuns corect și ai ajuns la naveta!")
            print("Nava de comandă te ajutat să calatoresti până pe Pământ.")
            print("Acuma esti blocat intrun muzeu al timpului pe Pământ.")
            print("Mult noroc la următoarea provocare!")
            puncte + 1
            break
        else:
            print("Ai răspuns greșit și ai pierdut jocul.")
            print("Răspunsul corect este Marte.")
            print("")
            continue

    elif alegere == "2":
        print("Ai ales coridorul din dreapta și ai ajuns pe planeta vulcanică.")
        print("Un robot te poate ajuta să te întorci la stație.")
        print("El cere 5 cristale pentru fiecare minut de călătorie.")
        print("Drumul va dura 12 minute.")
        cost_cristale = 5 * 12
        cristale = normalize_input(
            input("Câte cristale trebuie să-i dai robotului? ")
        )

        if cristale == str(cost_cristale):
            print("Ai dat numărul corect de cristale.")
            print("Robotul te-a dus înapoi la stația spațială.")
            print("")
            puncte + 1
            continue
        else:
            print("Nu ai dat destule cristale.")
            print("Robotul te-a lăsat pe planeta vulcanică.")
            print("Ai pierdut jocul.")
            continue

    elif alegere == "3":
         print("Ai ales coridorul din mijloc și ai ajuns pe planeta de gheață.")
        print("Un explorator te poate duce înapoi la stație.")
        print("Călătoria costă 18 unități de combustibil pe kilometru,")
        print("iar distanța până la stație este de 4 kilometri.")
        cost_combustibil = 18 * 4
        combustibil = normalize_input(
            input("Câte unități de combustibil trebuie să plătești? ")
        )

        if combustibil == str(cost_combustibil):
            print("Ai plătit corect. Te-ai întors la stația spațială.")
            print("")
            puncte + 1
            continue
        else:
            print("Ai plătit greșit. Exploratorul a plecat fără tine.")
            print("Ai pierdut jocul.")
            continue

    else:
        print("Alegere invalidă. Te rog să scrii 1, 2 sau 3.")