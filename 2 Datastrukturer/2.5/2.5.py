#Oppgave 2.4

Liste = ["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
navn = []
alder = []

for i in range (0, len(Liste), 2):
    navn.append(Liste[i])
    alder.append(Liste[i + 1])


Liste_Folk = dict(zip(navn, alder))
Folk_Sortert = dict(sorted(Liste_Folk.items()))

print("Navn og alder sortert:")
for navn, alder in Folk_Sortert.items():
    print(f"{navn}: {alder}")