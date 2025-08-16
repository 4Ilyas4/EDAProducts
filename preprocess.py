import pandas as pd
import numpy as np

df = pd.read_excel("C:/Users/user/Desktop/DataScience/Training/ML/EDA/d4private/Реализация товаров за 2024 (по дням).xlsx") 
df = df.drop(['Unnamed: 1', 'Unnamed: 2', 'Unnamed: 3'], axis=1)
def get_length(value):
    if pd.isna(value):  
        return 0
    return len(str(value))
def replace_with_long_values(series):
    result = series.copy() 
    last_long_value = ''  
    for i in range(len(series)):
        value = str(series[i])  
        if len(value) > 18:  
            last_long_value = value.split(",")[1].strip()
        result[i] = last_long_value 
    return result
df['Продукт'] = replace_with_long_values(df['Код, Номенклатура'])
drop = list(df[df['Код, Номенклатура'].apply(get_length) > 18]['Код, Номенклатура'].index)
df = df.drop(drop)
df = df.rename(columns={'Код, Номенклатура':"Дата"})
nds = 0.10714413
df['НДС'] = df['НДС'].fillna(df['Стоимость'] * nds)
df['Стоимость'] = df['Стоимость'].fillna(df['НДС'] / nds)
df['Стоимость без скидок'] = df['Стоимость без скидок'].fillna(df['Стоимость'])
df = df.reset_index(drop=True)
df = df[df['Дата']!='00-00009536, Смак']
df.loc[159818:159833, 'Продукт'] = 'Смак'
df = df.reset_index(drop=True) 
df = df.drop(220992)
df.loc[220993:221032, 'Продукт'] = 'NO-00006404'
df = df.reset_index(drop=True)
df = df.drop(342180)
df.loc[342181:342187, 'Продукт'] = 'NO-00009111'
df = df.reset_index(drop=True)
df = df.drop(350966)
df['Дата'] = pd.to_datetime(df['Дата'], format='%d.%m.%Y %H:%M:%S')
df.to_csv("C:/Users/user/Desktop/DataScience/Training/ML/EDA/d4private/preprocessed.csv", index=False)
