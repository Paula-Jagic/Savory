from flask import Flask, render_template, abort
from markupsafe import escape
from extensions import db, migrate
from models import Recipe
app=Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///savory.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)

migrate.init_app(app, db)



@app.route("/")
def home():

    featured_recipes = db.session.scalars(
        db.select(Recipe)
        .where(
            Recipe.visibility == "public",
            Recipe.status == "published"
        )
        .order_by(Recipe.id)
        .limit(3)
    ).all()

    return render_template(
        "home.html",
        recipes=featured_recipes
    )


@app.route("/recipes")
def recipes():

    all_recipes = db.session.scalars(
        db.select(Recipe)
        .where(
            Recipe.visibility == "public",
            Recipe.status == "published"
        )
        .order_by(Recipe.created_at.desc(), Recipe.id.desc())
    ).all()

    return render_template(
        "recipes.html",
        recipes=all_recipes
    )

@app.route("/recipes/<int:recipe_id>")
def recipe_detail(recipe_id):

    recipe = db.session.scalar(
        db.select(Recipe).where(
            Recipe.id == recipe_id,
            Recipe.visibility == "public",
            Recipe.status == "published"
        )
    )

    if recipe is None:
        abort(404)

    return render_template(
        "recipe_detail.html",
        recipe=recipe
    )


@app.route("/favorites")
def favorites():
    return render_template("favorites.html")


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)