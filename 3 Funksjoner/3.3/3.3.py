def rgb_til_hex(red: int, green: int, blue: int) -> str:
    if not (0 <= red <= 255):
        raise ValueError(f"Rød verdi {red} er ugyldig. 0 til 255.")
    if not (0 <= green <= 255):
        raise ValueError(f"Grønn verdi {green} er ugyldig. 0 til 255.")
    if not (0 <= blue <= 255):
        raise ValueError(f"Blå verdi {blue} er ugyldig. 0 til 255.")
    hex_code = f"#{red:02X}{green:02X}{blue:02X}"
    return hex_code
if __name__ == "__main__":
    print("Skriv inn RGB-verdier")
    
    try:
        red = int(input("Rød verdi (0-255): "))
        green = int(input("Grønn verdi (0-255): "))
        blue = int(input("Blå verdi (0-255): "))
        hex_code = rgb_til_hex(red, green, blue)
        print(f"RGB({red}, {green}, {blue}) = {hex_code}")
    except ValueError as e:
        print(f"Feil: {e}")
