import pandas as pd
import numpy as np

#Reading the csv file first
df = pd.read_csv(r"csv file") #r is for raw string
print(df.head())

#replace 'NaN' value to actual 'NaN' value
df.replace('NaN', np.nan,inplace = True)

#Checking the missing values
print("\nMissing Values are in each column")
print(df.isnull().sum())


#filling all the numeric data using mean function
df['Salary'].fillna(df['Salary'].mean(),inplace = True)
df['Performance_Score'].fillna(df['Performance_Score'].mean(), inplace = True)
df['Projects_Completed'].fillna(df['Projects_Completed'].mean(), inplace= True)
df['Overtime_Hours'].fillna(df['Overtime_Hours'].mean(), inplace= True)
df['Bonus'].fillna(df['Bonus'].mean(), inplace= True)

#Filling all the text data Like Name,Years Experience, Position,Department
df['Years_Experience'].fillna(df['Years_Experience'].mean(), inplace= True)
df['Name'].fillna(df['Name'].mode(), inplace = True)
df['Department'].fillna(df['Department'].mode(),inplace = True)
#remove duplicate files
df.drop_duplicates(inplace=True)

#replace negative salaries
df['Salary']= np.where(df['Salary']<0,df['Salary'].mean(),df['Salary'])

#saving the cleaned data
df.to_csv(r"csv file")          

print("\n Data Cleaning completed")
print("\nRemaining missing values")
print(df.isnull().sum())