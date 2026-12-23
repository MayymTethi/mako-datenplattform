from modell import Marktlokation,Marktpartner, Marktpartner_Typ


#print(Marktlokation.calc_pruefziffer("1000000002"))

# malo = Marktlokation("51238696781","test")
# print(malo)

print(Marktpartner("1234567891021", "TestMP", "NB"))
print(Marktpartner("1234567891021", "TestMP", Marktpartner_Typ.NB))

print(Marktpartner_Typ("MSB").value)
#print(Marktpartner("1234567891021", "TestMP", "NBB"))

# daten = malo.to_dict()

# malo1 = Marktlokation.from_dict(daten)
# print(malo1)

