import pandas as pd
import pickle

# load dataset
data = pd.read_csv("dataset/cafe_menu.csv")

# load trained model
model = pickle.load(open("model/rating_model.pkl","rb"))

def get_item_details(item_name):

    result = data[data['item'].str.lower() == item_name.lower()]

    if not result.empty:

        item = result.iloc[0]

        # predict rating using ML model
        predicted_rating = model.predict([[item['price']]])[0]

        return {
            "item": item['item'],
            "price": item['price'],
            "rating": round(predicted_rating,2),
            "category": item['category']
        }

    return None


def recommend_items(category):

    recommendations = data[data['category'] == category]

    return recommendations['item'].tolist()