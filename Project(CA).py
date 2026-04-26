# ==============================
# CRIME DATA ANALYSIS PROJECT
# ==============================

# 1. IMPORT LIBRARIES
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# ==============================
# 2. LOAD DATASET
# ==============================

df = pd.read_excel(r"D:\crime_dataset_updated_final_.xlsx")

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

# ==============================
# 3. DATA CLEANING
# ==============================

# Remove missing values
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

print("\nCleaned Data Shape:", df.shape)

# ==============================
# 4. OBJECTIVE 1: MOST FREQUENT CRIME TYPE
# ==============================

crime_type = df.groupby('Crime_Type')['Cases'].sum().sort_values(ascending=False)

plt.figure()
crime_type.plot(kind='bar')
plt.title("Top Crime Types")
plt.xlabel("Crime Type")
plt.ylabel("Cases")
plt.show()

# ==============================
# 5. OBJECTIVE 2: CRIME BY STATE
# ==============================

state = df.groupby('State')['Cases'].sum().sort_values(ascending=False)

plt.figure()
state.plot(kind='bar')
plt.title("Crime by State")
plt.xlabel("State")
plt.ylabel("Cases")
plt.show()

# ==============================
# 6. OBJECTIVE 3: CRIME TREND OVER YEARS
# ==============================

yearly = df.groupby('Year')['Cases'].sum()

plt.figure()
yearly.plot(marker='o')
plt.title("Crime Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Cases")
plt.show()

# ==============================
# 7. OBJECTIVE 4: GENDER-WISE CRIME
# ==============================

gender = df.groupby('Victim_Gender')['Cases'].sum()

plt.figure()
gender.plot(kind='pie', autopct='%1.1f%%')
plt.title("Crime by Gender")
plt.ylabel("")
plt.show()

# ==============================
# 8. OBJECTIVE 5: SOLVED VS UNSOLVED
# ==============================

# Create new column
df['Status'] = df['Arrests'].apply(lambda x: 'Solved' if x > 0 else 'Unsolved')

status = df.groupby('Status')['Cases'].sum()

plt.figure()
status.plot(kind='pie', autopct='%1.1f%%')
plt.title("Solved vs Unsolved Cases")
plt.ylabel("")
plt.show()

# ==============================
# 9. EXTRA: CORRELATION (EDA)
# ==============================

corr = df.corr(numeric_only=True)

plt.figure()
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.show()

# ==============================
# 10. EXTRA: OUTLIER DETECTION
# ==============================

plt.figure()
sns.boxplot(x=df['Cases'])
plt.title("Outlier Detection (Cases)")
plt.show()

print("\nProject Completed Successfully")