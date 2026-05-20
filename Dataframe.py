import pandas as pd
dic = {"Employee":["ali","raza"],
       "Department":["CS","SE"]}
s = pd.DataFrame(dic, index=["Person 1", "Person 2"])
print(s)