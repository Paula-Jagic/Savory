from extensions import db
from datetime import datetime, timezone


class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(254),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    first_name = db.Column(
        db.String(100)
    )

    last_name = db.Column(
        db.String(100)
    )

    bio = db.Column(
        db.Text
    )

    profile_image = db.Column(
        db.String(500)
    )

    cookbook_title = db.Column(
        db.String(150)
    )

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    last_login_at = db.Column(
        db.DateTime
    )
    recipes = db.relationship(
        "Recipe",
        back_populates="author"
    )

    def __repr__(self):
        return f"<User {self.username}>"

class Category(db.Model):

    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    def __repr__(self):
        return f"<Category {self.name}>"

class Cuisine(db.Model):

    __tablename__ = "cuisines"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    def __repr__(self):
        return f"<Cuisine {self.name}>"

class Recipe(db.Model):

    __tablename__ = "recipes"

    id = db.Column(db.Integer, primary_key=True)

    author_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id")
    )

    cuisine_id = db.Column(
        db.Integer,
        db.ForeignKey("cuisines.id")
    )

    title = db.Column(db.String(200), nullable=False)

    description = db.Column(db.Text)

    difficulty = db.Column(db.String(20))

    prep_time = db.Column(db.Integer)

    cook_time = db.Column(db.Integer)

    rest_time = db.Column(db.Integer)

    servings = db.Column(db.Integer)

    estimated_cost = db.Column(db.Numeric(10, 2))

    currency = db.Column(db.String(3), default="EUR")

    origin = db.Column(db.String(200))

    story = db.Column(db.Text)

    visibility = db.Column(
        db.String(20),
        default="private",
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="draft",
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    published_at = db.Column(db.DateTime)

    author = db.relationship(
        "User",
        back_populates="recipes"
    )

    category = db.relationship("Category")

    cuisine = db.relationship("Cuisine")

    __table_args__ = (
        db.CheckConstraint(
            "servings > 0",
            name="check_positive_servings"
        ),
        db.CheckConstraint(
            "visibility IN ('public', 'private')",
            name="check_recipe_visibility"
        ),
        db.CheckConstraint(
            "status IN ('draft', 'published')",
            name="check_recipe_status"
        ),
        db.CheckConstraint(
            "prep_time >= 0 AND cook_time >= 0 AND rest_time >= 0",
            name="check_recipe_times"
        ),
    )
    ingredients = db.relationship(
        "RecipeIngredient",
        back_populates="recipe",
        cascade="all, delete-orphan",
        order_by="RecipeIngredient.position"
    )
    instructions = db.relationship(
        "Instruction",
        back_populates="recipe",
        cascade="all, delete-orphan",
        order_by="Instruction.step_number"
    )
    images = db.relationship(
        "RecipeImage",
        back_populates="recipe",
        cascade="all, delete-orphan",
        order_by="RecipeImage.position"
    )
    @property
    def cover_image(self):

        for image in self.images:

            if image.is_cover:
                return image

        return self.images[0] if self.images else None

    def __repr__(self):
        return f"<Recipe {self.title}>"

class Ingredient(db.Model):

    __tablename__ = "ingredients"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False
    )

    normalized_name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    category = db.Column(db.String(100))

    created_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    is_verified = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    @property
    def cover_image(self):

        for image in self.images:

            if image.is_cover:
                return image

        return self.images[0] if self.images else None

    def __repr__(self):
        return f"<Ingredient {self.name}>"

class Unit(db.Model):

    __tablename__ = "units"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(50), nullable=False)

    symbol = db.Column(
        db.String(15),
        unique=True,
        nullable=False
    )

    unit_type = db.Column(
        db.String(30),
        nullable=False
    )

    conversion_factor = db.Column(
        db.Numeric(12, 6),
        nullable=False
    )

    __table_args__ = (
        db.CheckConstraint(
            "conversion_factor > 0",
            name="check_conversion_factor"
        ),
    )

    def __repr__(self):
        return f"<Unit {self.symbol}>"

class RecipeIngredient(db.Model):

    __tablename__ = "recipe_ingredients"

    id = db.Column(db.Integer, primary_key=True)

    recipe_id = db.Column(
        db.Integer,
        db.ForeignKey("recipes.id"),
        nullable=False,
        index=True
    )

    ingredient_id = db.Column(
        db.Integer,
        db.ForeignKey("ingredients.id"),
        nullable=False,
        index=True
    )

    unit_id = db.Column(
        db.Integer,
        db.ForeignKey("units.id")
    )

    quantity = db.Column(db.Numeric(10, 3))

    preparation_note = db.Column(db.String(200))

    is_optional = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    position = db.Column(db.Integer, nullable=False)

    recipe = db.relationship(
        "Recipe",
        back_populates="ingredients"
    )

    ingredient = db.relationship("Ingredient")

    unit = db.relationship("Unit")

    __table_args__ = (
        db.CheckConstraint(
            "quantity > 0",
            name="check_ingredient_quantity"
        ),
        db.UniqueConstraint(
            "recipe_id",
            "position",
            name="unique_ingredient_position"
        ),
    )

class Instruction(db.Model):

    __tablename__ = "instructions"

    id = db.Column(db.Integer, primary_key=True)

    recipe_id = db.Column(
        db.Integer,
        db.ForeignKey("recipes.id"),
        nullable=False,
        index=True
    )

    step_number = db.Column(
        db.Integer,
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    duration_minutes = db.Column(db.Integer)

    temperature_celsius = db.Column(db.Integer)

    image_path = db.Column(db.String(500))

    recipe = db.relationship(
        "Recipe",
        back_populates="instructions"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "recipe_id",
            "step_number",
            name="unique_recipe_step"
        ),
        db.CheckConstraint(
            "step_number > 0",
            name="check_step_number"
        ),
    )


class RecipeImage(db.Model):
    __tablename__ = "recipe_images"

    id = db.Column(db.Integer, primary_key=True)

    recipe_id = db.Column(
        db.Integer,
        db.ForeignKey("recipes.id"),
        nullable=False
    )

    image_path = db.Column(
        db.String(500),
        nullable=False
    )

    alt_text = db.Column(db.String(255))

    is_cover = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    position = db.Column(
        db.Integer,
        nullable=False,
        default=1
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    recipe = db.relationship(
        "Recipe",
        back_populates="images"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "recipe_id",
            "image_path",
            name="uq_recipe_image_path"
        ),
    )