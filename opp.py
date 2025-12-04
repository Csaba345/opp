from Diak import Diak
def sorokban() -> list[str]:
    f  = open("suli.txt", "r", encoding="utf-8")
    f.readline()
    sorok = f.readlines()
    f.close()
    return sorok
def objektum_lista(sorok: list[str]) -> list[Diak]:
    diakok = []
    for i in range(len(sorok)):
       adatok = sorok[i].strip().split("/")
       diak = Diak(adatok[0], adatok[1], adatok[2])
       diak.append(diak)
    return diakok

def lidta_kiir(diakok: list[Diak]):
    for i in range(len(diakok)):
        print(diakok[i])

def atlag(diakok: list[Diak]):
    osszesz = 0
    for i in range(len(diakok)):
        osszesz += diakok[i].atlag
    return osszesz

def teljes():
    sorok = sorokban()
    diakok = objektum_lista(sorok)
    #print(diakok[0].nev)
    print(len(diakok))
    print(f"A suliátlag: {atlag(diakok):.2f}")
    print(f"A suliátlag: {round(atlag(diakok)),2}")