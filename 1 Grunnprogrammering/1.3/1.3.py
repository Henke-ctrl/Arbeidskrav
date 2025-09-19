Tall = int(input("Gi meg tallet du ønsker gangetabellen til: "))

print("Din gangetabell er: ")
for i in range(1,11):
    tabell = Tall * i
    print (Tall, "x", i, "=", tabell)