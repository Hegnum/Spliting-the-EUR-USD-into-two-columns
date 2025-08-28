import pandas as pd

#Setting up the dataframes, or in simple words, reading the excel file and specifying sheet
fx = pd.read_excel(
    r"C:\Users\kroko\OneDrive\Desktop\Python Programms\Excel_Junior_Analyst_Exercise_REGEN.xlsx",
    sheet_name="FX_Rates")

#Spliting the EUR/USD column into two  separate columns
fx[['From', 'To']] = fx['Pair'].str.split('/', expand=True)

#Now the data should be separated into two columns
print(fx)