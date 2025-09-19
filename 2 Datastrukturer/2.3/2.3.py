Navn = ['Cecilie', 'Bjørn', 'Tor', 'Anna']
Alder = [28, 30, 24, 25]

Folk = dict(zip(Navn, Alder))

for navn, alder in Folk.items():
    print(f"{navn} er {alder} år gammel")
