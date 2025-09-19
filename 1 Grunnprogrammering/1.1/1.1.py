#Innlevering arbeidskrav Python

#Oppgave1:Lag et program som ber brukeren om ˚a skrive inn et positivt heltall (int)
#og finner summen av alle tall f ra 1 til dette tallet (inkluder ogs˚a tallet i
#summen). Summen skal beregnes ved hjelp av en for-løkke.

Tall = int(input("Gi meg et positivt heltall: "))
Summen = 0

for x in range (1, Tall, +1):
    Summen += x

print("Summen din er: ", Summen)
