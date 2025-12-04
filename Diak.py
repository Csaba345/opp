#Név/Évfolyam/Átlag
class Diak:
    def __init__(self, nev, evfolyam, atlag):
        self.nev = nev
        self.evfolyam = evfolyam
        self.atlag = float(atlag.rep ("," , "."))

