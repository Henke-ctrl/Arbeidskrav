def gyldig_IP(adresse: str) -> bool:
    oppdeling = adresse.split(".")

    if len(oppdeling) != 4:
        return False

    for del_str in oppdeling:
        if not del_str.isdigit():
            return False
    
        tall = int(del_str)

        if tall < 0 or tall > 255:
            return False
    
        if del_str != str(tall):
            return False
    
    return True

ip_adresse = input("Gi meg en IP-adresse: ")

if gyldig_IP(ip_adresse):
    print("Den er gyldig")
else: 
    print("Den er ikke gyldig")