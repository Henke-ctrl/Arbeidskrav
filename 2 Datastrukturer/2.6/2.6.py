Liste = ["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
navn = []
alder = []

for i in range (0, len(Liste), 2):
    navn.append(Liste[i])
    alder.append(Liste[i + 1])

print("Navn: ", navn)
print("Alder: ", alder)

