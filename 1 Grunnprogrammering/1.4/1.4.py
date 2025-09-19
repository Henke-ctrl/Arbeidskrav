frukt = ["eple", "banan", "appelsin", "drue", "kiwi"]
print("Her er listen din over frukt: ")

for i, f in enumerate(frukt):
    print(i, ":", f)

Ord1 = int(input("Hvilket ord skal byttes?: "))
Ord2 = int(input("Og med hvilket ord?: "))

if 0 <= Ord1 < len(frukt) and 0 <= Ord2 < len(frukt):
    frukt[Ord1], frukt[Ord2] = frukt[Ord2], frukt[Ord1] 
    print("Her er den nye listen din over frukt: ", frukt)
else:
    print("Ugyldig indeks! Prøv igjen med tall mellom 0 og 4")