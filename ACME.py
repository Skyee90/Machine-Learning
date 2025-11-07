from urllib.request import urlretrieve

medical_charges_url = "https://raw.githubusercontent.com/JovianML/opendatasets/master/data/medical-charges.csv"
urlretrieve(medical_charges_url, "medical.csv")

# so what we did here: we downloaded the data to medical.csv

import pandas as pd
medical_df = pd.read_csv("medical.csv")

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Show the first 10 rows of the dataset
print(medical_df.head(10))
print()
print(medical_df.info())
print()
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
print(medical_df.describe())

# so the importtant thing i need to read my data in jupyter notebook.....
# to readc and understand data mathemaically.....
# to make and read data a lot easier we need to check the values if there anything wrong or not or missing or not 
# i need to make sure the data im going to use is perfectly fine... 

# so now after doing everythiing we need to save our data......

# import jovian
# jovian.commit()
# these are the commands used in notebook to save thee file....































