import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# load dataset
data = pd.read_csv("../dataset/cafe_menu.csv")

# features and target
X = data[['price']]
y = data['rating']

# create model
model = LinearRegression()

# train model
model.fit(X, y)

# save model
pickle.dump(model, open("rating_model.pkl", "wb"))

print("Model trained successfully!")