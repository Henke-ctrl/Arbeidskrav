from datetime import datetime

def antall_dager(dato1: str, dato2: str) -> int:
    dt1 = datetime.strptime(dato1, "%d/%m/%Y")
    dt2 = datetime.strptime(dato2, "%d/%m/%Y")
    return abs((dt1 - dt2).days)
    
if __name__ == "__main__":
    print("Skriv inn to datoer i formatet dd/mm/yyyy")
    dato1 = input("Første dato: ")
    dato2 = input("Andre dato: ")
    
    resultat = antall_dager(dato1, dato2)
    print(f"Antall dager mellom {dato1} og {dato2}: {resultat} dager")
