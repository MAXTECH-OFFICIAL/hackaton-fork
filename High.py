def high():
    while True:
        puncte = 0
        print("Te afli pe un hol și ajungi la final la o ușă. Pe ea scrie vânătoarea de comori.")
        #1
        print("În prima cameră este o ușă.În spatele ușii se află 200 de puncte")
        print("Pentru a deshide ușa, trebuie să răspunzi corect la o întrebare.")
        print("Întrebare și răspuns: Unde-i mingea când dai gol?")
        if input().lower()=="între bare":
            print("Corect! Ușa s-a deschis și ai câștigat 200 de puncte!")
            puncte += 200

        else:
            print("Răspuns greșit! Ușa nu s-a deschis și nu ai câștigat puncte.")
        #2
        print("În următoarea cameră este o ușă.În spatele ușii se află 500 de puncte.")
        print("Pentru a deshide ușa, trebuie să răspunzi corect la o întrebare.")
        print("Pe o masă se află un coș cu 5 mere. În cameră intră 5 copii, iar fiecare copil ia câte un măr din coș. La final, în coș mai rămâne totuși un măr. Cum este posibil?")
        if input().lower()=="unul dintre copii a luat coșul cu tot măr":
            print("Corect! Ușa s-a deschis și ai câștigat 500 de puncte!")
            puncte += 500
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
            puncte += 100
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
            puncte += 100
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
            puncte += 100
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
            puncte += 100
        else:
            print("GRESIT!")

        #7
        