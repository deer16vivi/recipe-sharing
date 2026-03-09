"""
Database Models for Recipe Sharing Website
Defines all database tables and their relationships
"""

from app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

# ===== Association Tables =====
# These handle many-to-many relationships between tables

# Recipe-Category relationship (a recipe can have multiple categories)
recipe_category = db.Table(
    'recipe_category',
    db.Column('recipe_id', db.Integer, db.ForeignKey('recipe.id'), primary_key=True),
    db.Column('category_id', db.Integer, db.ForeignKey('category.id'), primary_key=True)
)


# ===== User Model =====
class User(db.Model):
    """
    Represents a user account in the system
    
    Attributes:
        id: Unique user identifier (Primary Key)
        username: Unique username for login
        email: User's email address
        password_hash: Hashed password (never store plain text!)
        bio: User's profile biography
        created_at: Account creation timestamp
        recipes: Relationship to user's recipes
        comments: Relationship to user's comments
    """
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    bio = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    recipes = db.relationship('Recipe', backref='author', lazy=True, cascade='all, delete-orphan')
    comments = db.relationship('Comment', backref='author', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """
        Hash and set the user's password
        Args: password (str): Plain text password
        """
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """
        Verify password against stored hash
        Args: password (str): Plain text password to check
        Returns: bool: True if password matches, False otherwise
        """
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


# ===== Category Model =====
class Category(db.Model):
    """
    Represents a recipe category (e.g., Dessert, Main Course, etc.)
    
    Attributes:
        id: Unique category identifier (Primary Key)
        name: Category name (e.g., "Vegetarian", "Quick & Easy")
        description: Description of the category
        recipes: Relationship to recipes in this category
    """
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text, default='')
    
    # Relationship
    recipes = db.relationship('Recipe', secondary=recipe_category, backref='categories', lazy=True)
    
    def __repr__(self):
        return f'<Category {self.name}>'


# ===== Recipe Model =====
class Recipe(db.Model):
    """
    Represents a recipe shared by a user
    
    Attributes:
        id: Unique recipe identifier (Primary Key)
        title: Recipe title
        description: Recipe description/overview
        ingredients: List of ingredients (formatted text)
        instructions: Step-by-step cooking instructions
        prep_time: Preparation time in minutes
        cook_time: Cooking time in minutes
        servings: Number of servings
        author_id: Foreign Key to User (who created the recipe)
        created_at: Recipe creation timestamp
        updated_at: Last update timestamp
        comments: Relationship to recipe's comments
    """
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    ingredients = db.Column(db.Text, nullable=False)  # Stored as text, line-separated
    instructions = db.Column(db.Text, nullable=False)  # Stored as text, line-separated
    prep_time = db.Column(db.Integer, default=0)  # Minutes
    cook_time = db.Column(db.Integer, default=0)  # Minutes
    servings = db.Column(db.Integer, default=4)
    author_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    comments = db.relationship('Comment', backref='recipe', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Recipe {self.title}>'


# ===== Comment Model =====
class Comment(db.Model):
    """
    Represents a comment on a recipe
    
    Attributes:
        id: Unique comment identifier (Primary Key)
        content: Comment text
        author_id: Foreign Key to User (who wrote the comment)
        recipe_id: Foreign Key to Recipe (which recipe this comment is on)
        created_at: Comment creation timestamp
        updated_at: Last update timestamp
    """
    
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    recipe_id = db.Column(db.Integer, db.ForeignKey('recipe.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Comment by {self.author.username}>'
