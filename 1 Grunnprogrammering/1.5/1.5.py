#Innlevering arbeidskrav Python

#Oppgave1.5: Utvid Oppgave 1.3 slik at brukeren kan angi et intervall [m, n] i stedet for 1-10, og programmet skriver ut en pent formatert tabell for tallet i hele intervallet.


start = int(input("Startverdi: "))
slutt = int(input("Sluttverdi: "))

print("    ", end="")
for i in range(start, slutt + 1):
    print("{:4}".format(i), end="")
print()

print("   " + "----" * (slutt - start + 1))

for i in range(start, slutt + 1):
    print("{:3} /".format(i), end="")
    for j in range(start, slutt + 1):
        print("{:4}".format(i * j), end="")
    print()






