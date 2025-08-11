import pandas as pd
import numpy as np

exam_data = {'name': ['Anastasia','Dima','Katherine','James','Mathew','Laura','Jhon','Kevin','Michal',
                      'Emily'],
        'score': [12.5,9,16.5,np.nan,9,20,14.5,np.nan,8,19],
         'attempts': [1,3,2,3,2,3,1,1,2,1],
        'qualify' :['yes','no','yes','no','yes','no','no','yes','yes','no']}
labels = ['a','b','c','d','e','f','g','h','i','j']

df = pd.DataFrame(exam_data , index = labels)
print('Summary of the basic information about this DataFrame and its Data: ')
print(df.info())




import pandas as pd
import numpy as np

exam_data = {'name': ["Hisham",'Abrar','Tanvir','Toki','Anas','Ferdous','Kaji','Rakibul','Hasan'],
        'score': [12.5,9,16,5,np.nan,9,20,14.5,np.nan,8,19],
        'attempts': [1,3,2,3,1,2,1,1,2,1],
        'qualify': ['yes','no','yes','no','yes','no','no','yes']}
labels = ['a','b','c','d','e','f','g','h','i','j']

df = pd.DataFrame(exam_data, index = labels)
print("Summary of the basic information about this DataFrame and its Data: ")
print(df.info())


import pandas as pd
import  numpy as np

exam_data ={'name': ["Hisham",'Abrar','Jashim','Rafiq','Jarin','Tanha','Rifat'],
            'score': [12.4,5,6,9.4,3,10.4,4],
            'attempts': [1,2,3,2,3,3,2,3,2,1],
            'qualify': ['yes','no','yes','no','yes','no','yes','no','yes','no']}
labels = ['a','b','c','d','e','f','g','h','i','j']

df = pd.DataFrame(exam_data, index = labels)
print("Summary of the basic information about this DataFrame and its Data: ")
print(df.info())


import pandas as pd
import numpy as np
exam_data = {'name': ["Hisham",'Abrar','Tanha','Rafid','Rifat','Toki','Jishan'],
        'score': [12.4,4,4,5,3,2,5,6,7],
        'attempts': [1,2,3,2,3,4,3,2,1,3],
        'qualify': ['yes','no','yes','yes','yes','yes','no','no']}
labels = ['a','b','c','d','e','f','g','h']

df = pd.DataFrame(exam_data, index = labels)
print("Summary of the basic information about this DataFrame and its Data: ")
print(df.info())



import pandas as pd
import numpy as np
exam_data = {'name': ['Hisham','Tanvir','Sajid','Adil','Siam','Nafis','Anas'],
             'score': [12.5,6,7,4,5,np.nan,5,3,np.nan,6],
             'attempts':[1,3,2,3,2,4,2,1,3,2],
             'qualify':['yes','no','yes','no','yes','no','no','yes','no']}
labels = ['a','b','c','d','e','f','g','h']

df = pd.DataFrame(exam_data, index = labels)
print("Summary of the basic information about this DataFrame and its Data: ")
print(df.Info())