from django.shortcuts import render, HttpResponse
import datetime, os
def ahoj_svet(request):
    return HttpResponse("Ahoj svet")

def o_mne(request):
    kontext = {
        "meno": "Jozef",
        "vek": 18,
        "zaluby": ["programovanie", "lezenie", "anime"]
    }
    return render(request, "ulohy/o_mne.html", kontext)

def rozvrh(request):
    hodiny = [
        {"cislo":1, "predmet": "Programovanie"},
        {"cislo":2, "predmet": "Programovanie"},
        {"cislo":3, "predmet": "Matematika"},
        {"cislo":4, "predmet": "Prax"},
        {"cislo":5, "predmet": "Prax"},
        {"cislo":6, "predmet": "Anglický jazyk"}
    ]
    return render(request, "ulohy/rozvrh.html", {"den": "Pondelok", "hodiny": hodiny})

def pozdrav(request):
    meno = request.GET.get("meno","") # .get() najde a vrati hodnotu prvu s indexom(klucom) meno, ak ho nenajde vlozi prazdny string
    return render(request, "ulohy/pozdrav.html", {"meno": meno} )

def sucet(request):
    vysledok = None
    if request.method == "POST":
        cislo1 = float(request.POST["a"])
        cislo2 = float(request.POST["b"])
        vysledok = cislo1 + cislo2
    return render(request, "ulohy/sucet.html", {"vysledok": vysledok})

def kalkulacka(request):
    vysledok = None
    if request.method == "POST":
        cislo1 = float(request.POST["a"])
        cislo2 = float(request.POST["b"])
        operator = request.POST["vyber_operatora"]
        if operator == "+":
            vysledok = cislo1 + cislo2
        elif operator == "-":
            vysledok = cislo1 - cislo2
        elif operator == "*":
            vysledok = cislo1 * cislo2
    return render(request, "ulohy/kalkulacka.html", {"vysledok": vysledok})

def super_kalkulacka(request):
    vysledok = None
    if request.method == "POST":
        try:
            cislo1 = float(request.POST["a"])
            cislo2 = float(request.POST["b"])
        except ValueError:
            return render(request, "ulohy/super_kalkulacka.html", {"error_text": "Nesprávny formát čísla"})  
        operator = request.POST["vyber_operatora"]
        try:
            if operator == "+":
                vysledok = cislo1 + cislo2
            elif operator == "-":
                vysledok = cislo1 - cislo2
            elif operator == "*":
                vysledok = cislo1 * cislo2
            elif operator == "/":
                vysledok = cislo1 / cislo2
            elif operator == "//":
                vysledok = cislo1 // cislo2
            elif operator == "%":
                vysledok = cislo1 % cislo2
        except ZeroDivisionError as err:
            print(type(err).__name__)
            if type(err) == ZeroDivisionError:
                print("returning error_text")
                return render(request, "ulohy/super_kalkulacka.html", {"error_text": "Nie je možné deliť nulou."})    
            print("returning whitout error_text")
    return render(request, "ulohy/super_kalkulacka.html", {"vysledok": vysledok})
    

def obdlznik(request):
    vysledok = None
    if request.method == "POST":
        try:
            cislo1 = float(request.POST["a"])
            cislo2 = float(request.POST["b"])
            operator = request.POST["operator"]
            if operator == "obvod":
                        vysledok = round(2 *(cislo1 + cislo2), 2)
            elif operator == "obsah":
                vysledok = round(cislo1 * cislo2, 2)
        except ValueError:
            vysledok = "Nemozem pracovat s pismenami"
        
        
    return render(request, "ulohy/obdlznik.html", {"vysledok": vysledok})

def vek(request):
    vek = None
    if request.method == "POST":
        x = datetime.datetime.now()
        akt_rok = x.year
        rok_narodenia = int(request.POST["rok"])
        vek = akt_rok - rok_narodenia
    return render(request, "ulohy/vek.html", {"vek": vek})

def index(request):
    return render(request, "ulohy/index.html")

def bmi(request):
    if request.method == "POST":
        try:
            vyska = float(request.POST["vyska"])
            vaha = float(request.POST["vaha"])
        except ValueError:
            return render(request, "ulohy/bmi.html", {"error_text": "Invalidná hodnota."}) 
        vyska = vyska / 100
        meno = request.POST["meno"]
        priezvisko = request.POST["priezvisko"]
        bmi = vaha / (vyska ** 2)
        if (vyska <= 0):
            return render(request, "ulohy/bmi.html", {"error_text": "Invalidná výška."}) 
        if (vaha <= 0):
            return render(request, "ulohy/bmi.html", {"error_text": "Invalidná váha."})  
        print(f"bmi je: {bmi}")
        print(f"vaha je: {vaha}")
        print(f"vyska je: {vyska}")
        if (meno == "Michal") and (priezvisko == "Šutek"):
            return render(request, "ulohy/bmi.html", {"bmi": "Kategória: Normálna (optimálna) hmotnosť"})
        if bmi < 18.5:
            return render(request, "ulohy/bmi.html", {"bmi": "Kategória: Podváha"})  
        if bmi < 25.0:
            return render(request, "ulohy/bmi.html", {"bmi": "Kategória: Normálna (optimálna) hmotnosť"})
        if bmi < 30.0:
            return render(request, "ulohy/bmi.html", {"bmi": "Kategória: Nadváha"})
        if bmi < 35.0:
            return render(request, "ulohy/bmi.html", {"bmi": "Kategória: Obezita I. stupňa"})
        if bmi < 40.0:
            return render(request, "ulohy/bmi.html", {"bmi": "Kategória: Obezita II. stupňa"})
        
        return render(request, "ulohy/bmi.html", {"bmi":"Kategória: Obezita III. stupňa (ťažká obezita)"})
    print("vracia bmi ako NONE")
    return render(request, "ulohy/bmi.html",{"bmi": None})

def prevod_casu(request):
    cas = None
    if request.method == "POST":
        pocet_sekund = int(request.POST["sekundy"])
        dni = round(pocet_sekund / 86400)
        hodiny = round((pocet_sekund - (dni * 86400)) / 3600)
        minuty = round(((pocet_sekund - (dni * 86400)) - (hodiny * 3600)) / 60)
        sekundy = round((pocet_sekund - (dni * 86400)) - (hodiny * 60 * 60) - (minuty * 60))
        return render(request, "ulohy/prevod_casu.html", {"cas": f"D:{dni}  H:{hodiny}  M:{minuty}s:{sekundy}"})
    return render(request, "ulohy/prevod_casu.html", {"cas": cas})