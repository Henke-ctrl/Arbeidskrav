Liste = ["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
navn = []


for i in range (0, len(Liste), 2):
    person = {"navn": Liste[i], "alder": Liste[i+1]}
    navn.append(person)

for person in navn:
    print(f"navn: {person['navn']}, alder: {person['alder']}")



