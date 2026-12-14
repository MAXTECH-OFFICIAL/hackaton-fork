def high():
    while True:
        print("Te afli pe un hol și ajungi la final la o ușă. Pe ea scrie vânătoarea de comori.")
        #1
        print("În prima cameră este o ușă.În spatele ușii se află 200 de puncte")
        print("Pentru a deshide ușa, trebuie să răspunzi corect la o întrebare.")
        print("Întrebare și răspuns: Unde-i mingea când dai gol?")
        if input().lower()=="între bare":
            print("Corect! Ușa s-a deschis și ai câștigat 200 de puncte!")
        else:
            print("Răspuns greșit! Ușa nu s-a deschis și nu ai câștigat puncte.")
        #2
        print("În următoarea cameră este o ușă.În spatele ușii se află 500 de puncte.")
        print("Pentru a deshide ușa, trebuie să răspunzi corect la o întrebare.")
        print("Pe o masă se află un coș cu 5 mere. În cameră intră 5 copii, iar fiecare copil ia câte un măr din coș. La final, în coș mai rămâne totuși un măr. Cum este posibil?")
        if input().lower()=="unul dintre copii a luat coșul cu tot măr":
            print("Corect! Ușa s-a deschis și ai câștigat 500 de puncte!")
        else:
            print("Răspuns greșit! Ușa nu s-a deschis și nu ai câștigat puncte.")
        #3
        print("Intri în urmatoarea camera si pe o tablita vezi următoarea cerinta iar pe fiecare usa este cate o optiune. Alege optiunea corecta.")
        print()
        print('Intri în Visual Studio, deschizi terminalul si scrii:')
        print('git commit -m "Initial commit"')
        print()
        print("Ce inseamna -m?")
        print()
        print("1. Mesaj")
        print("2. Marcaj de timp")
        print("3. Un parametru fara sens")
        print()

        raspuns = input("Alege o usa (1, 2 sau 3): ")

        if raspuns == "1":
            print("CORECT!")
        else:
            print("GRESIT!")

        #4
        print("Intri in urmatoarea camera si pe o tablita vezi urmatoarea cerinta iar pe fiecare usa este cate o optiune. Alege optiunea corecta.")
        print()
        print("Intri pe GitHub intr-un repository oarecare si vrei sa creezi o tabla Kanban. Din ce sectiune a GitHub faci asta?")
        print("Optiunea 1 : Wiki")
        print("Optiunea 2 : Proiete")
        print("Optiunea 3 : Code")
        print()

        raspuns = input("Alege o usa (1, 2 sau 3): ")

        if raspuns == "2":
            print("CORECT!")
        else:
            print("GRESIT!")

        #5
        print("Intri in urmatoarea camera si pe o tablita vezi urmatoarea cerinta iar pe fiecare usa este cate o optiune. Alege optiunea corecta.")
        print()
        print("Intri in Visual Studio la sectiunea de terminal si vrei sa descarci local un repository de pe GitHub. Ce comanda folosesti.")
        print()
        print("Optiunea 1 : git pull (linkul repository-ului)")
        print("Optiunea 2 : git push origin main")
        print("Optiunea 3 : mkdir (linkul repository-ului)")
        print()

        raspuns = input("Alege o usa (1, 2 sau 3): ")

        if raspuns == "1":
            print("CORECT!")
        else:
            print("GRESIT!")

        #6
        print("Intri in urmatoarea camera si pe o tablita vezi urmatoarea cerinta iar pe fiecare usa este cate o optiune. Alege optiunea corecta.")
        print()
        print("Vrei sa stergi un fisier de pe Github din terminal. Ce comanda folosesti?")
        print()
        print("Optiunea 1 : git pull origin main")
        print("Optiunea 2 : git rm (numele fisierului)")
        print("Optiunea 3 : git commit -m delete file")
        print()

        raspuns = input("Alege o usa (1, 2 sau 3): ")

        if raspuns == "2":
            print("CORECT!")
        else:
            print("GRESIT!")

        #7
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
                print("Ai intrat in următoarea cameră.")
                print(" In fața ta sunt 3 uși: ")
                print("Una care te duce în camera următoare,")
                print(" alta care te duce la Polul Nord,")
                print(" iar alta care te duce in mijlocol pământului.")
                print("Pe cele trei uși sunt niște semne.")
            print("")
            print("Pe ușa din dreapta este un simbolul focului,")
            print("pe cea din stânga este o busola,")
            print("si pe ușa din mijloc este o săgeată.")
            print("Alege o ușa, dar fii atent, semnele pot să te ducă in eroare!")
            print("pentru a alege usa din stanga scrie 1")
            print("pentru a alege usa din dreapta scrie 2")
            print("pentru a alege usa din mijloc scrie 3") 
            print("")
            if show_intro:
                print("============================================")
                show_intro = False

            alegere = normalize_input(input("ce usa alegi:"))

            if alegere == "1":
                print("Ai ales ușa din stânga, busola te duce la Polul Nord.")
                print("Bine ca tocmai ca trecea pe acolo un om cu o sanie. El sa oprit sa te ia cu el inapoi in camera cu usi, dar a trebuit sa ii dai $27 pe kilometru pentru a te duce inapoi, iar pana la camera cu usi sunt 59 de kilometri1.")
                cost_transport = 27 * 59
                transport = normalize_input(input("Cât te costă transportul? ")).replace(" ", "")
                if transport == "$" + str(cost_transport):
                    print("Ai platit corect, omul te-a dus inapoi in camera cu usi.")
                    continue
                else:
                    print("Ai platit gresit, omul te-a lasat in mijlocul drumului si a plecat.")
                    print("Ai pierdut jocul.")
                    break
            elif alegere == "2":
                print("Ai ales ușa din dreapta, simbolul focului te duce in mijlocul pământului.")
                print("Un duh tocmai a ajuns acolo si te intreaba daca vrei sa te ajute sa iesi de acolo, dar pentru asta trebuie sa ii dai 3 pietre pretioase pentru fiecare minut care ii dureaza sa te scoata de acolo. Duhul spune ca te poate scoate in 15 minute.")
                cost_pietre = 3 * 15
                pietre = normalize_input(input("Câte pietre pretioase ii dai duhului? ")).replace(" ", "")
                if int(pietre) == cost_pietre:
                    print("Ai dat corect, duhului i-a luat 15 minute sa te scoata de acolo.")
                    print("Ai iesit din mijlocul pământului si te-ai intors in camera cu usi.")
                    continue
                else:
                    print("Ai dat gresit, duhului i-a luat 15 minute sa te scoata de acolo, dar tu nu i-ai dat destule pietre pretioase.")
                    print("Duhul s-a enervat si te-a duce la loc in mijlocul pământului.")
                    print("Ai pierdut jocul.")
                    break
            elif alegere == "3":
                print("Ai ales ușa din mijloc, săgeata te duce in camera următoare.")
                print("Felicitări, ai ales usa correcta! Acuma mai trebuie sa raspunzi doar la o singura întrebare pentru a câștiga jocul.")
                raspuns = normalize_input(input("Care este cel mai înalt munte din România? "))
                if raspuns == normalize_input("Muntele Moldoveanu"):
                    print("Felicitări, ai răspuns corect! Ai trecut la următoarea cameră.")
                    break
                else:
                    print("Ai răspuns greșit! Ai pierdut jocul.")
                    print("Răspunsul corect este Muntele Moldoveanu.")
                    break

        #8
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
            print("Ai intrat in camera urmatoare.")
            print("podeaua este acoperita cu un covor.")
            print("cand ai tras covorul sa dovedit a fi un portal.")
            print("Ai fost ne atent si ai picat in portal care te a dus pe o statie spatiala.")
            if show_intro:
                print("============================================")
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
            print("în stânga este un fulg de nea,")
            print("iar pe coridorul din mijloc este o stea.")
            print("Alege un coridor cu grijă!")
            print("Pentru coridorul din stânga, scrie 1.")
            print("Pentru coridorul din dreapta, scrie 2.")
            print("Pentru coridorul din mijloc, scrie 3.")
            print("")

            alegere = normalize_input(input("Ce coridor alegi? "))

            if alegere == "1":
                print("Ai ales coridorul din stânga și ai ajuns pe planeta de gheață.")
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
                    continue
                else:
                    print("Ai plătit greșit. Exploratorul a plecat fără tine.")
                    print("Ai pierdut jocul.")
                    break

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
                    continue
                else:
                    print("Nu ai dat destule cristale.")
                    print("Robotul te-a lăsat pe planeta vulcanică.")
                    print("Ai pierdut jocul.")
                    break

            elif alegere == "3":
                print("Ai ales coridorul din mijloc și ai ajuns la nava de comandă.")
                print("Felicitări! Mai ai de răspuns la o singură întrebare.")
                raspuns = normalize_input(
                    input("Care planetă este cunoscută drept Planeta Roșie? ")
                )

                if raspuns == normalize_input("Marte"):
                    print("Felicitări, ai răspuns corect și ai câștigat jocul!")
                    break
                else:
                    print("Ai răspuns greșit și ai pierdut jocul.")
                    print("Răspunsul corect este Marte.")
                    break

            else:
                print("Alegere invalidă. Te rog să scrii 1, 2 sau 3.")

        #9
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

        #10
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
                print("Te-ai trezit într-o cameră secretă dintr-un castel vechi.")
                print("În fața ta sunt trei uși:")
                print("una duce spre biblioteca inundată,")
                print("alta spre atelierul mecanic,")
                print("iar cea din mijloc duce la ieșirea din castel.")
                print("Fiecare ușă are o încuietoare cu un indiciu numeric.")
            print("")
            print("Pe ușa din dreapta este un angrenaj,")
            print("pe cea din stânga este o carte,")
            print("iar pe ușa din mijloc este o cheie.")
            print("Alege o ușă și rezolvă indiciul ca să te întorci sau să evadezi!")
            print("Pentru ușa din stânga scrie 1.")
            print("Pentru ușa din dreapta scrie 2.")
            print("Pentru ușa din mijloc scrie 3.")
            print("")
            if show_intro:
                print("============================================")
                show_intro = False

            alegere = normalize_input(input("Ce ușă alegi? "))
            puncte = 0
            if alegere == "1":
                print("Ai intrat în biblioteca inundată.")
                print("Pe lacăt este scris șirul: 7, 22, 67, 202, __.")
                print("Care este următorul număr din șir?")
                raspuns = normalize_input(input("Răspunsul tău: "))

                if raspuns == "607":
                    print("Ai descifrat codul și te-ai întors în camera cu uși.")
                    puncte + 1
                    continue
                else:
                    print("Cod greșit. Ușa bibliotecii s-a blocat.")
                    print("Ai pierdut jocul. Răspunsul corect era 607.")
                    continue

            elif alegere == "2":
                print("Ai ajuns în atelierul mecanic.")
                print("Un mecanism ascunde un număr.")
                print("Înmulțește numărul cu 2, adaugă 19, apoi împarte rezultatul la 5.")
                print("Rezultatul este 17. Care era numărul de la început?")
                raspuns = normalize_input(input("Răspunsul tău: "))

                if raspuns == "33":
                    print("Ai găsit numărul și te-ai întors în camera cu uși.")
                    puncte + 1
                    continue
                else:
                    print("Ai introdus un număr greșit.")
                    print("Ai pierdut jocul. Răspunsul corect era 33.")
                    continue

            elif alegere == "3":
                print("Ai ales ușa din mijloc și ai ajuns la ieșirea din castel.")
                print("Mai ai de rezolvat ultimul indiciu pentru a câștiga.")
                print("Codul are trei cifre nenule.")
                print("Cifra sutelor este de trei ori cifra unităților.")
                print("Cifra zecilor este cu 2 mai mare decât cifra unităților.")
                print("Suma celor trei cifre este 17. Care este codul?")
                raspuns = normalize_input(input("Introdu codul numeric: "))

                if raspuns == "953":
                    print("Cod corect! Ai descuiat ieșirea și ai câștigat jocul!")
                    puncte + 1
                    break
                else:
                    print("Cod greșit. Ai pierdut jocul. Răspunsul corect era 953.")
                    continue

            else:
                print("Alegere invalidă. Introdu 1, 2 sau 3.")
