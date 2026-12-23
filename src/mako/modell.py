import math
from dataclasses import dataclass
from enum import Enum


def calc_pruefziffer(ziffern):
    sum_odd = 0
    sum_even = 0
    
    for i in range(len(ziffern)):
        if (i+1)%2 == 0:
            sum_even += int(ziffern[i])
        else:
            sum_odd += int(ziffern[i])

    pruefziffer = sum_odd + 2*sum_even
    pruefziffer = math.ceil(pruefziffer/10)*10 - pruefziffer

    return pruefziffer

def check_malo(malo):
    if len(malo) != 11 or not (malo.isdecimal() and malo.isascii()):
        raise ValueError("MALO_ID muss 11 Zeichen lang und ausschliesslich Numerisch sein.")

    if calc_pruefziffer(malo[:10]) != int(malo[10]):
        raise ValueError(f"Prüfziffer der MALO_ID ist falsch, korrekt wäre: {calc_pruefziffer(malo[:10])}") 

def check_melo(melo):
    if len(melo) != 33:
        raise ValueError("MELO_ID muss 33 Stellen lang sein.")

    if not melo.startswith("DE"):
        raise ValueError("Ländercode der MELO_ID muss mit DE beginnen.")

    if not (melo[2:8].isdecimal() and melo[2:8].isascii()):
        raise ValueError("Netzbetreibernummer der MELO_ID an den Stellen 3 bis 8 muss Numerisch sein.")

    if not (melo[8:13].isdecimal() and melo[8:13].isascii()):
        raise ValueError("Postleitzahl der MELO_ID an den Stellen 9 bis 13 muss Numerisch sein.")
    
    if not (melo[13:33].isalnum() and melo[13:33].isascii()):
        raise ValueError("Individuelle Zählpunktnummer der MELO_ID an den Stellen 14 bis 33 muss Alphanumerisch sein.")

class Marktlokation:
    def __init__(self, malo_id, name = None):
        self.malo_id = malo_id
        self.name = name

    @property
    def malo_id(self):
        return self._malo_id

    @malo_id.setter
    def malo_id(self, value):
        check_malo(value)
        self._malo_id = value

    def __repr__(self):
        return f"Marktlokation({self.malo_id!r},{self.name!r})"

    def to_dict(self):
        return dict(malo_id = self.malo_id, name = self.name)

    @classmethod
    def from_dict(cls, data):
        malo_id = data["malo_id"] # nutzen wenn ein Feld niemals None haben darf
        name    = data.get("name") # nutzen wenn ein Feld auch None haben kann

        return cls(malo_id, name)


class Marktpartner_Typ(Enum):
    LF  = "LF"
    NB  = "NB"
    MSB = "MSB"

@dataclass
class Marktpartner:
    mp_id  : str
    mp_name: str
    mp_typ : Marktpartner_Typ

    def __post_init__(self):
        if len(self.mp_id) != 13 or not (self.mp_id.isdecimal() and self.mp_id.isascii()):
            raise ValueError("MP_ID muss 13 Zeichen lang und ausschliesslich Numerisch sein.")

        self.mp_typ = Marktpartner_Typ(self.mp_typ)

@dataclass
class Messlokation:
    melo_id: str
    name   : str
    malo_id: str
    
    def __post_init__(self):
        check_melo(self.melo_id)
        check_malo(self.malo_id)

class Zaehler_art(Enum):
    IMS  = "IMS"
    KME  = "KME"
    MME  = "MME"

@dataclass 
class Zaehler:
    zaehler_id : str
    name       : str
    zaehler_art: Zaehler_art
    melo_id    : str

    def __post_init__(self):
        if len(self.zaehler_id) != 14 or not (self.zaehler_id.isalnum() and self.zaehler_id.isascii()):
            raise ValueError("ZAEHLER_ID muss Alphanumerisch sein und 14 Zeichen lang.")
            

        check_melo(self.melo_id)
        self.zaehler_art = Zaehler_art(self.zaehler_art)

@dataclass
class Prozess:
    prozess_id : str
    typ        : str
    status     : str
    datum      : str

