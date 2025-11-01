import pandas as pd
import numpy

examdata = {'name': ['Alfred', 'Thompson', 'Karlsson', 'Abu Talib', 'Lil Godd', 'Maverick', 'April'], 
            'score': [90.5, 99.5, 59.2, 60, 41, 67, 98.04],
            'attempts': [1, 1, 2, 3, 1, 1, 2],
            'qualify': ['yes', 'yes', 'no', 'yes', 'yes', 'no', 'no'],
            
            }
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
df = pd.DataFrame(examdata, index=labels)
print(df)
print(df.info())