from flask import Flask
from markupsafe import escape
app=Flask(__name__)

recipes_data = [
    {
        "id": 1,
        "name": "Italian Margherita Pizza",
        "category": "Lunch",
        "time": 45,
        "difficulty": "Medium",
        "servings": 4
    },
    {
        "id": 2,
        "name": "Strawberry Pancakes",
        "category": "Breakfast",
        "time": 20,
        "difficulty": "Easy",
        "servings": 2
    },
    {
        "id": 3,
        "name": "Creamy Chicken Pasta",
        "category": "Dinner",
        "time": 30,
        "difficulty": "Easy",
        "servings": 3
    },
    {
        "id": 4,
        "name": "Chocolate Lava Cake",
        "category": "Dessert",
        "time": 35,
        "difficulty": "Hard",
        "servings": 4
    },
    {
        "id": 5,
        "name": "Mediterranean Chicken Salad",
        "category": "Salad",
        "time": 15,
        "difficulty": "Easy",
        "servings": 2
    }
]

@app.route("/")
def home():
    print("Someone visited the homepage")
    return "Welcome to Savory!"

@app.route("/recipes/<int:recipe_id>")
def recipe_detail(recipe_id):

    for recipe in recipes_data:

        if recipe["id"] == recipe_id:
             return f"{recipe['name']} | {recipe['time']} min | {recipe['difficulty']}"

    return "Recipe not found", 404

if __name__=="__main__":
    app.run(debug=True)