dato_input = input("Skriv inn en dato (dd/mm/yyyy): ")

deler = dato_input.split("/")
if len(deler) != 3:
    print("Ugyldig format! Bruk dd/mm/yyyy.")
else:
    dag, maaned, aar = deler
    if not (dag.isdigit() and maaned.isdigit() and aar.isdigit()):
        print("Datoen må bestå av tall!")
    else:
        dag = int(dag)
        maaned = int(maaned)
        aar = int(aar)
        
        if maaned < 1 or maaned > 12:
            print("Ugyldig måned.")
        elif dag < 1 or dag > 31:
            print("Ugyldig dag.")
        else:
            print(f"Datoen {dato_input} ser ut til å være gyldig.")

