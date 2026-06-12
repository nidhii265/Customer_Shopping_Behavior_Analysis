import binary
import pandas as pd
import sqlalchemy

df=pd.read_csv("customer_shopping_behavior.csv")
print(df.head(6))
print(10*"\n")

df.info()
print(10*"\n")

print(df.describe())
print(10*"\n")

print(df.describe(include="all"))

print(df.isnull().sum())

df['Review Rating']= df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
print(df.isnull().sum())


df.columns=df.columns.str.lower()                                #THIS LINE LOWERS EVERY COLUMN TO LOWER[ EVEN 'AGE' ]
df.columns=df.columns.str.replace(' ','_')
df=df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
print(df.columns)

labels=['Young Adult','Adult','Middle-Aged','Senior']
df['age_group']=pd.qcut(df['Age'],q=4,labels=labels)
                                    #VERY_IMP_LINE       #df.to_csv("customer_shopping_behavior.csv",index=False)
print(df[['Age','age_group']].head(7))


frequency_mapping={
    'Fortnightly': 14,
    'Weekly':7,
    'Monthly':30,
    'Quarterly':90,
    'Bi-Weekly':14,
    'Annually':365,
    'Every 3 months':90
}


df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)

print(df[['purchase_frequency_days','frequency_of_purchases']].head(8))


print(df[['discount_applied','promo_code_used']].head(10))
print("\n")
print((df['discount_applied']==df['promo_code_used']).all())

print(df.columns)
df=df.drop('promo_code_used',axis=1)            #drops 'promo_code_used' column
print(df.columns)

from sqlalchemy import create_engine
 #CONNECT TO POSTGREsql

username= "postgres"
password = "Shri9743"
host = "localhost"
port = "5432"
database = "data_analytics-proj"

engine= create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")

#engine= create_engine(f"postgresql+psycopg2://postgres:Shri9743@localhost:5432/data_analytics-proj")
print("connected successfully.")
 #LOAD DATAFRAME INTO POSTGRESQL

table_name="customer"
df.columns=df.columns.str.lower().str.strip().str.replace(' ','_')
df=df.convert_dtypes()

df.to_sql(table_name,engine,if_exists='replace',index=False)
# print(f"Data successfully loaded into '{table_name}' in database '{database}'.")

