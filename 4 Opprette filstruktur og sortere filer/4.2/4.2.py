import os

def sorter_filer():
    files_mappe = None
    
    if os.path.exists("Files"):
        files_mappe = "Files"
    elif os.path.exists("../4.1/Files"):
        files_mappe = "../4.1/Files"
    else:
        print("Feil: Files mappen finnes ikke!")
        print("Kjør først 4.1.py for å opprette filer.")
        return
    
    os.makedirs("SortedFiles", exist_ok=True)
    os.makedirs("SortedFiles/txt-files", exist_ok=True)
    os.makedirs("SortedFiles/csv-files", exist_ok=True)
    os.makedirs("SortedFiles/log-files", exist_ok=True)
    
    filer = os.listdir(files_mappe)
    flyttet = 0
    
    for filnavn in filer:
        if filnavn.endswith('.txt'):
            mappe = "SortedFiles/txt-files"
        elif filnavn.endswith('.csv'):
            mappe = "SortedFiles/csv-files"
        elif filnavn.endswith('.log'):
            mappe = "SortedFiles/log-files"
        else:
            continue
        
        with open(f"{files_mappe}/{filnavn}", 'r') as kilde:
            innhold = kilde.read()
        
        with open(f"{mappe}/{filnavn}", 'w') as dest:
            dest.write(innhold)
        
        print(f"Flyttet: {filnavn}")
        flyttet += 1
    
    print(f"Ferdig! Flyttet {flyttet} filer.")

if __name__ == "__main__":
    sorter_filer()
