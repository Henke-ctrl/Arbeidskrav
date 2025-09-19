def sjanger_utlaant():
    filnavn = "../bokutlån.csv"
    sjangere = {}
    
    with open(filnavn, 'r', encoding='utf-8') as fil:
        linjer = fil.readlines()
        
    for i, linje in enumerate(linjer):
        if i == 0:
            continue
        
        rader = linje.strip().split(',')
        
        if len(rader) >= 8:
            sjanger = rader[3].strip()
            if sjanger in ['Fantasy', 'Krim', 'Sakprosa', 'Fiksjon']:
                if sjanger in sjangere:
                    sjangere[sjanger] += 1
                else:
                    sjangere[sjanger] = 1
    
    for sjanger, antall in sjangere.items():
        print(f"{sjanger}: {antall}")

def main():
    sjanger_utlaant()

if __name__ == "__main__":
    main()
