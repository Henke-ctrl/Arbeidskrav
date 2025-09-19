Liste = ["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
navn = []
alder = []

for i in range (0, len(Liste), 2):
    navn.append(Liste[i])
    alder.append(Liste[i + 1])

Liste_Folk = dict(zip(navn, alder))

Folk_Sortert = dict(sorted(Liste_Folk.items(), key=lambda item: item[1], reverse=True))
print("Sortert etter alder: ")
for navn, alder in Folk_Sortert.items():
    print(f"{navn}: {alder}")