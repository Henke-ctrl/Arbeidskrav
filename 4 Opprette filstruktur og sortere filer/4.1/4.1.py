import random
import os

def lag_filer():
    mappe = "Files"
    filtyper = ['.txt', '.csv', '.log']
    tegn = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    
    if not os.path.exists(mappe):
        os.makedirs(mappe)
    
    for i in range(30):
        lengde = random.randint(5, 10)
        navn = ""
        
        for j in range(lengde):
            navn += random.choice(tegn)
        
        filtype = random.choice(filtyper)
        filnavn = navn + filtype
        filsti = os.path.join(mappe, filnavn)
        
        with open(filsti, 'w') as fil:
            pass
        
        print(f"Laget: {filnavn}")

if __name__ == "__main__":
    lag_filer()