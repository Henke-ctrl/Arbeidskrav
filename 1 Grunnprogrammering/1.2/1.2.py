#Innlevering arbeidskrav Python

#Oppgave1.2:Skriv et program som ber brukeren skrive inn to setninger. Programmet
#skal deretter sammenligne lengden p˚a de to setningene og skrive ut hvilken
#som er lengst og antall karakterer det er i denne setningen.

Setning_1 = input("Gi meg en setning: ")
Setning_2 = input("Gi meg enda en setning: ")
antall_bokstaver1 = len(Setning_1.replace(" ", ""))
antall_bokstaver2 = len(Setning_2.replace(" ", ""))


if Setning_1 > Setning_2:
    print("Setningen din er:", Setning_1," og setningen har: ", antall_bokstaver1, "bokstaver")

else:
     print("Setningen din er: ", Setning_2, "Setningen har: ", antall_bokstaver2, "bokstaver")