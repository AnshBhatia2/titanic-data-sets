import pandas as pd

data = pd.read_csv("test.csv")

#particular column out of condition
child_names = data.loc[data["Age"] < 18, "Name"]
print(child_names)

#slicing
print(data.iloc[17:30, 5:15])


#changing value in dataset
data.iloc[1:5, 5] = "John Bendo"
print(data["Name"])

##save data to local
data.to_csv("changedData.csv")
