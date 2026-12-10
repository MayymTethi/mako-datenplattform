class Marktlokation:
    def __init__(self, malo_id):
        self.malo_id = malo_id
        self.name = None

    @property
    def malo_id(self):
        return self._malo_id

    @malo_id.setter
    def malo_id(self, value):
        if len(value) != 11 or not (value.isdecimal() and value.isascii()):
            raise ValueError("malo_id must be 11 characters long and numeric")
        
        self._malo_id = value

    
