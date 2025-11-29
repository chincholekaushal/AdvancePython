#...................................................................................................................

# Pickle ( Seralization)

#...................................................................................................................

import pickle

data=["john","blake","martin","tiger"]  #python object

byte=pickle.dumps(data)  #convert python object----byte stream
print(byte)

d=pickle.loads(byte)  #convert byte stram----python object
print(d)

#...................................................................................................................