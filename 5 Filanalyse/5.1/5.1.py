import csv

def les_bokutlan_fil():
    filnavn = "bokutlån.csv"
    total_forlengelse = 0
    
    with open(filnavn, 'r', encoding='utf-8') as fil:
        reader = csv.DictReader(fil)
        
        for rad in reader:
            forlengelse = rad.get('Forlenget', '').strip()
            
            if forlengelse != '' and forlengelse != 'NULL':
                try:
                    forlengelse_dager = int(forlengelse)
                    total_forlengelse += forlengelse_dager
                except ValueError:
                    pass
    
    print(f"Total antall dager forlengelse: {total_forlengelse}")

if __name__ == "__main__":
    les_bokutlan_fil()