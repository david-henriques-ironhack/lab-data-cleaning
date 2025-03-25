import pandas as pd
cash = pd.read_csv('/Users/miguelmoreno/Desktop/IRONHACK/week_3_day_3/project-ironhack-payments-en/project_dataset/extract - cash request - data analyst.csv')
cash.head()
cash.columns
cash.sample(15)