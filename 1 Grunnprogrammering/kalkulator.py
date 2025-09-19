def addisjon(a, b):
    return a + b

def subtraksjon(a, b):
    return a - b

def multiplikasjon(a, b):
    return a * b

def divisjon(a, b):
    if b != 0:
        return a / b
    else:
        return "Kan ikke dele på null"

def kalkulator():
    print("Enkel kalkulator")
    print("1. Addisjon")
    print("2. Subtraksjon") 
    print("3. Multiplikasjon")
    print("4. Divisjon")
    
    valg = input("Velg operasjon (1-4): ")
    
    try:
        tall1 = float(input("Første tall: "))
        tall2 = float(input("Andre tall: "))
        
        if valg == "1":
            resultat = addisjon(tall1, tall2)
            print(f"{tall1} + {tall2} = {resultat}")
        elif valg == "2":
            resultat = subtraksjon(tall1, tall2)
            print(f"{tall1} - {tall2} = {resultat}")
        elif valg == "3":
            resultat = multiplikasjon(tall1, tall2)
            print(f"{tall1} * {tall2} = {resultat}")
        elif valg == "4":
            resultat = divisjon(tall1, tall2)
            print(f"{tall1} / {tall2} = {resultat}")
        else:
            print("Ugyldig valg")
            
    except ValueError:
        print("Ugyldig tall format")

if __name__ == "__main__":
    kalkulator()
