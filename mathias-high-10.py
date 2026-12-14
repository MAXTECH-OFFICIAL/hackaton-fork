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
