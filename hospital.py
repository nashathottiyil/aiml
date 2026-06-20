import pandas as pd
from sklearn.model_selection import train_test_split
data = pd.read_csv("data.csv")


features= data[["currentage","chol","bp"]]
labels = data["op"]

trainx,testx,trainlab,testlab=train_test_split(features,labels,test_size=0.2)
print(len(trainx))
print(len(testx))
print(len(trainlab))
print(len(testlab))
