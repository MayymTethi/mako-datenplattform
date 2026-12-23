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

class Marktlokation:
    def __init__(self, malo_id, name = None):
        self.malo_id = malo_id
        self.name = name

    @property
    def malo_id(self):
        return self._malo_id

    @malo_id.setter
    def malo_id(self, value):
        if len(value) != 11 or not (value.isdecimal() and value.isascii()):
            raise ValueError("MALO_ID muss 11 Zeichen lang und ausschliesslich Numerisch sein.")

        if calc_pruefziffer(value[:10]) != int(value[10]):
           raise ValueError(f"Prüfziffer der MALO_ID ist falsch, korrekt wäre: {calc_pruefziffer(value[:10])}") 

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
    mp_id: str
    mp_name: str
    mp_typ: Marktpartner_Typ

    def __post_init__(self):
        if len(self.mp_id) != 13 or not (self.mp_id.isdecimal() and self.mp_id.isascii()):
                    raise ValueError("MP_ID muss 13 Zeichen lang und ausschliesslich Numerisch sein.")

        self.mp_typ = Marktpartner_Typ(self.mp_typ)

