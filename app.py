from flask import Flask, render_template, abort
from markupsafe import escape
from extensions import db, migrate
import models
app=Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///savory.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)

migrate.init_app(app, db)

recipes_data = [
  {
    "id": 1,
    "name": "Italian Margherita Pizza",
    "category": "Lunch",
    "time": 45,
    "difficulty": "Medium",
    "servings": 4,
    "ingredients": [
        "500 g pizza dough",
        "200 g tomato sauce",
        "250 g mozzarella",
        "Fresh basil",
        "2 tbsp olive oil"
    ],
    "instructions": [
        "Preheat the oven to 240°C.",
        "Roll out the pizza dough.",
        "Spread the tomato sauce over the dough.",
        "Add mozzarella and drizzle with olive oil.",
        "Bake for 10–15 minutes until cooked through.",
        "Finish with fresh basil and serve."
    ]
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
    return render_template(
        "home.html",
        recipes=recipes_data[:3]
    )


@app.route("/recipes")
def recipes():
    return render_template(
        "recipes.html",
        recipes=recipes_data
    )


@app.route("/recipes/<int:recipe_id>")
def recipe_detail(recipe_id):

    for recipe in recipes_data:

        if recipe["id"] == recipe_id:
            return render_template(
                "recipe_detail.html",
                recipe=recipe
            )

    abort(404)


@app.route("/favorites")
def favorites():
    return render_template("favorites.html")


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)