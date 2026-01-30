import numpy as np
import pandas as pd

def grades(students:list ): 
    students_df = pd.DataFrame(students, columns=['Name', 'Class', 'Grade'])
    
    classes_df = students_df[['Class', 'Grade']].groupby('Class', as_index=False).agg({'Grade':'median'}).astype({'Grade':int})
    
    classes_list = classes_df.values.tolist()
    
    return classes_list

students = [["Rita", "1a", 3], ["Sue", "1a", 6], ["Bob", "1a", 8], ["Bob2", "1b", 6]]
print(grades(students))