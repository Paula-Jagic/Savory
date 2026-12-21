from app import app
from seed_data import recipes_data
from extensions import db
from models import RecipeImage, Recipe, User

from models import (
    User,
    Recipe,
    Category,
    Cuisine,
    Ingredient,
    Unit,
    RecipeIngredient,
    Instruction
)

from datetime import datetime, timezone
from werkzeug.security import generate_password_hash

import secrets

def get_or_create(model, defaults=None, **kwargs):

    obj = db.session.scalar(
        db.select(model).filter_by(**kwargs)
    )

    if obj is None:

        values = {**kwargs, **(defaults or {})}

        obj = model(**values)

        db.session.add(obj)

        db.session.flush()

    return obj

def seed_categories():

    categories = [
        "Breakfast",
        "Lunch",
        "Dinner",
        "Dessert",
        "Snack",
        "Drinks",
        "Salad",
        "Soup",
        "Appetizer",
        "Side Dish",
        "Bread",
        "Sauce"
    ]

    for name in categories:

        get_or_create(
            Category,
            name=name
        )

    print("Categories ready.")


def seed_cuisines():

    cuisines = [
        "Croatian",
        "Italian",
        "French",
        "Mexican",
        "Japanese",
        "Chinese",
        "Indian",
        "Greek",
        "Spanish",
        "American",
        "German",
        "Turkish",
        "Thai",
        "Korean",
        "Mediterranean",
        "International"
    ]

    for name in cuisines:

        get_or_create(
            Cuisine,
            name=name
        )

    print("Cuisines ready.")

def seed_units():

    units = [
        ("Gram", "g", "mass", 1),
        ("Kilogram", "kg", "mass", 1000),
        ("Milligram", "mg", "mass", 0.001),
        ("Milliliter", "ml", "volume", 1),
        ("Liter", "l", "volume", 1000),
        ("Teaspoon", "tsp", "volume", 5),
        ("Tablespoon", "tbsp", "volume", 15),
        ("Piece", "pcs", "count", 1)
    ]

    for name, symbol, unit_type, factor in units:

        get_or_create(
            Unit,
            symbol=symbol,
            defaults={
                "name": name,
                "unit_type": unit_type,
                "conversion_factor": factor
            }
        )

    print("Units ready.")


def seed_ingredients():

    ingredients = {
        "Baking": [
            "Flour",
            "Sugar",
            "Brown sugar",
            "Baking powder",
            "Baking soda",
            "Yeast",
            "Cocoa powder",
            "Cornstarch",
            "Vanilla extract",
            "Pizza dough"
        ],

        "Dairy": [
            "Milk",
            "Butter",
            "Mozzarella",
            "Parmesan",
            "Cream cheese",
            "Heavy cream",
            "Yogurt",
            "Mascarpone",
            "Feta cheese"
        ],

        "Vegetables": [
            "Tomato",
            "Onion",
            "Garlic",
            "Carrot",
            "Potato",
            "Cucumber",
            "Lettuce",
            "Spinach",
            "Broccoli",
            "Bell pepper"
        ],

        "Fruit": [
            "Strawberry",
            "Banana",
            "Apple",
            "Lemon",
            "Orange",
            "Blueberry",
            "Raspberry",
            "Avocado"
        ],

        "Protein": [
            "Egg",
            "Chicken breast",
            "Beef",
            "Salmon",
            "Tuna",
            "Tofu"
        ],

        "Grains": [
            "Pasta",
            "Rice",
            "Oats",
            "Bread"
        ],

        "Spices": [
            "Salt",
            "Black pepper",
            "Paprika",
            "Cinnamon",
            "Oregano",
            "Basil",
            "Parsley"
        ],

        "Other": [
            "Olive oil",
            "Sunflower oil",
            "Water",
            "Honey",
            "Dark chocolate",
            "Tomato sauce"
        ]
    }

    for category, names in ingredients.items():

        for name in names:

            get_or_create(
                Ingredient,
                normalized_name=name.strip().casefold(),
                defaults={
                    "name": name,
                    "category": category,
                    "is_verified": True
                }
            )

    print("Ingredients ready.")

def seed_author():

    author = get_or_create(
        User,
        username="savory_kitchen",
        defaults={
            "email": "kitchen@savory.example",
            "password_hash": generate_password_hash(
                secrets.token_urlsafe(32)
            ),
            "first_name": "Savory",
            "last_name": "Kitchen",
            "cookbook_title": "The Savory Cookbook",
            "is_active": False
        }
    )

    return author

recipe_ingredients = {

    1: [
        ("Pizza dough", 500, "g"),
        ("Tomato sauce", 200, "g"),
        ("Mozzarella", 250, "g"),
        ("Basil", None, None),
        ("Olive oil", 2, "tbsp")
    ],

    2: [
        ("Flour", 200, "g"),
        ("Milk", 250, "ml"),
        ("Egg", 2, "pcs"),
        ("Sugar", 30, "g"),
        ("Strawberry", 150, "g"),
        ("Butter", 20, "g")
    ],

    3: [
        ("Pasta", 300, "g"),
        ("Chicken breast", 350, "g"),
        ("Heavy cream", 200, "ml"),
        ("Garlic", 2, "pcs"),
        ("Parmesan", 50, "g"),
        ("Olive oil", 1, "tbsp")
    ],

    4: [
        ("Dark chocolate", 200, "g"),
        ("Butter", 100, "g"),
        ("Egg", 3, "pcs"),
        ("Sugar", 80, "g"),
        ("Flour", 50, "g")
    ],

    5: [
        ("Chicken breast", 250, "g"),
        ("Lettuce", 150, "g"),
        ("Tomato", 2, "pcs"),
        ("Cucumber", 1, "pcs"),
        ("Feta cheese", 100, "g"),
        ("Olive oil", 2, "tbsp")
    ]
}
recipe_images = {

    "Italian Margherita Pizza": {
        "path": "images/recipes/margherita-pizza.png",
        "alt": "Italian Margherita pizza with mozzarella and basil"
    },

    "Strawberry Pancakes": {
        "path": "images/recipes/strawberry-pancakes.png",
        "alt": "Fluffy pancakes with fresh strawberries"
    },

    "Creamy Chicken Pasta": {
        "path": "images/recipes/creamy-chicken-pasta.webp",
        "alt": "Creamy pasta with grilled chicken and parmesan"
    },

    "Chocolate Lava Cake": {
        "path": "images/recipes/chocolate-lava-cake.png",
        "alt": "Chocolate lava cake with melted chocolate"
    },

    "Mediterranean Chicken Salad": {
        "path": "images/recipes/chicken-salad.webp",
        "alt": "Fresh chicken salad with vegetables and feta cheese"
    }
}

def seed_recipes():

    author = seed_author()

    cuisine_mapping = {
        1: "Italian",
        2: "International",
        3: "Italian",
        4: "French",
        5: "Mediterranean"
    }

    for data in recipes_data:

        existing_recipe = db.session.scalar(
            db.select(Recipe).filter_by(
                title=data["name"],
                author_id=author.id
            )
        )

        if existing_recipe:
            continue

        category = get_or_create(
            Category,
            name=data["category"]
        )

        cuisine = get_or_create(
            Cuisine,
            name=cuisine_mapping.get(
                data["id"],
                "International"
            )
        )

        recipe = Recipe(
            title=data["name"],
            author=author,
            category=category,
            cuisine=cuisine,
            difficulty=data["difficulty"],
            prep_time=data["time"],
            servings=data["servings"],
            visibility="public",
            status="published",
            published_at=datetime.now(timezone.utc)
        )

        db.session.add(recipe)
        db.session.flush()

        for position, item in enumerate(
            recipe_ingredients.get(data["id"], []),
            start=1
        ):

            name, quantity, symbol = item

            ingredient = get_or_create(
                Ingredient,
                normalized_name=name.casefold(),
                defaults={"name": name}
            )

            unit = None

            if symbol:

                unit = db.session.execute(
                    db.select(Unit).filter_by(symbol=symbol)
                ).scalar_one()

            recipe_ingredient = RecipeIngredient(
                recipe=recipe,
                ingredient=ingredient,
                quantity=quantity,
                unit=unit,
                position=position
            )

            db.session.add(recipe_ingredient)

        for step_number, description in enumerate(
            data.get("instructions", []),
            start=1
        ):

            instruction = Instruction(
                recipe=recipe,
                step_number=step_number,
                description=description
            )

            db.session.add(instruction)

    print("Recipes ready.")

def seed_database():

    with app.app_context():

        try:

            seed_categories()
            seed_cuisines()
            seed_units()
            seed_ingredients()
            seed_recipes()
            seed_recipe_images()

            db.session.commit()

            print("Database successfully seeded!")

        except Exception as error:

            db.session.rollback()

            print("Database seeding failed.")
            print(error)

            raise

def seed_recipe_images():

    author = User.query.filter_by(
        username="savory_kitchen"
    ).one()

    for title, image_data in recipe_images.items():

        recipe = Recipe.query.filter_by(
            title=title,
            author_id=author.id
        ).first()

        if recipe is None:
            print(f"Recipe not found: {title}")
            continue

        existing_image = RecipeImage.query.filter_by(
            recipe_id=recipe.id,
            image_path=image_data["path"]
        ).first()

        if existing_image is None:

            image = RecipeImage(
                recipe_id=recipe.id,
                image_path=image_data["path"],
                alt_text=image_data["alt"],
                is_cover=True,
                position=1
            )

            db.session.add(image)

            print(f"Image added: {title}")

    db.session.commit()

    print("Recipe images ready.")


if __name__ == "__main__":
    seed_database()