# RecipeShare - Recipe Sharing Website

A modern, beginner-friendly Flask web application for sharing and discovering recipes. Built with a beautiful beige and brown color scheme, responsive design, and complete CRUD functionality.

## 🌟 Features

### User Management
- ✅ **User Registration** - Easy sign-up with email and password
- ✅ **User Login/Logout** - Secure authentication with password hashing
- ✅ **Profile Management** - Update email, bio, and change password
- ✅ **User Portfolio** - Public profile page showing user's recipes

### Recipe Management
- ✅ **Create Recipes** - Add new recipes with ingredients, instructions, times, and categories
- ✅ **Edit Recipes** - Modify your own recipes
- ✅ **Delete Recipes** - Remove recipes (owner only)
- ✅ **View Recipes** - Detailed recipe pages with author info
- ✅ **Search Recipes** - Find recipes by title, ingredients, or description
- ✅ **Filter by Category** - Browse recipes by category

### Comments & Interaction
- ✅ **Add Comments** - Comment on any recipe (requires login)
- ✅ **Edit Comments** - Update your own comments
- ✅ **Delete Comments** - Remove your comments
- ✅ **View Comments** - See all comments on each recipe

### Category Management
- ✅ **Create Categories** - Add new recipe categories
- ✅ **Manage Categories** - View all categories and their usage
- ✅ **Delete Categories** - Remove categories (with confirmation)

### Design & UX
- ✅ **Responsive Design** - Works on desktop, tablet, and mobile
- ✅ **Beautiful UI** - Professional beige and brown color scheme
- ✅ **Form Validation** - Client-side and server-side validation
- ✅ **Flash Messages** - User feedback for actions
- ✅ **Navigation** - Intuitive menu system

## 📋 Database Schema

### Tables & Relationships

```
Users (User Model)
├── id (Primary Key)
├── username (Unique)
├── email (Unique)
├── password_hash
├── bio
├── created_at
└── Relationships
    ├── recipes (One-to-Many)
    └── comments (One-to-Many)

Categories (Category Model)
├── id (Primary Key)
├── name (Unique)
├── description
└── Relationships
    └── recipes (Many-to-Many via recipe_category)

Recipes (Recipe Model)
├── id (Primary Key)
├── title
├── description
├── ingredients
├── instructions
├── prep_time
├── cook_time
├── servings
├── author_id (Foreign Key → Users)
├── created_at
├── updated_at
└── Relationships
    ├── author (Many-to-One)
    ├── comments (One-to-Many)
    └── categories (Many-to-Many)

Comments (Comment Model)
├── id (Primary Key)
├── content
├── author_id (Foreign Key → Users)
├── recipe_id (Foreign Key → Recipes)
├── created_at
└── updated_at

recipe_category (Association Table)
├── recipe_id (Primary Key, Foreign Key)
└── category_id (Primary Key, Foreign Key)
```

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)
- Virtual environment (recommended)

### Installation Steps

1. **Clone or Download the Project**
   ```bash
   cd recipe-sharing-website
   ```

2. **Create and Activate Virtual Environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment**
   ```bash
   # Copy the example environment file
   cp .env.example .env

   # Edit .env and set your SECRET_KEY (at least 32 characters)
   # For example: SECRET_KEY=your-secret-key-12345678901234567890
   ```

5. **Create Database**
   ```bash
   # The database will be created automatically on first run
   # Or explicitly create it:
   python -c "from app import app, db; app.app_context().push(); db.create_all()"
   ```

6. **Add Initial Categories (Optional)**
   ```bash
   python -c "
   from app import app, db
   from models import Category
   
   with app.app_context():
       categories = [
           'Vegetarian',
           'Vegan',
           'Gluten-Free',
           'Quick & Easy',
           'Desserts',
           'Main Course'
       ]
       
       for cat_name in categories:
           if not Category.query.filter_by(name=cat_name).first():
               db.session.add(Category(name=cat_name))
       
       db.session.commit()
       print('Categories added successfully!')
   "
   ```

7. **Run the Application**
   ```bash
   python app.py
   ```

   The application will start at `http://localhost:5000`

## 🎨 Default Color Scheme

### Primary Colors
- **Deep Brown** (#5c4033) - Main heading and primary actions
- **Medium Brown** (#8b6f47) - Secondary elements
- **Light Brown** (#d4a574) - Accents and highlights

### Neutral Colors
- **Soft Beige** (#f5f1ed) - Main background
- **Cream** (#faf7f2) - Light backgrounds
- **Dark Gray-Brown** (#3e3e3e) - Body text

## 📁 Project Structure

```
recipe-sharing-website/
├── app.py                      # Main Flask application
├── models.py                   # Database models
├── requirements.txt            # Project dependencies
├── .env.example               # Environment configuration template
├── .gitignore                 # Git ignore file
│
├── routes/                    # Flask blueprints (organized routes)
│   ├── __init__.py
│   ├── auth.py               # Authentication routes (login, register)
│   ├── main.py               # Public routes (home, recipes, search)
│   └── dashboard.py          # Dashboard routes (CRUD operations)
│
└── templates/                # HTML templates with Jinja2
    ├── base.html            # Base template with navbar and styling
    ├── index.html           # Home page
    ├── recipe_detail.html   # Recipe details and comments
    ├── register.html        # Registration page
    ├── login.html           # Login page
    ├── user_profile.html    # Public user profile
    ├── search_results.html  # Search results page
    ├── 404.html            # 404 error page
    ├── 500.html            # 500 error page
    │
    └── dashboard/          # Dashboard templates (user area)
        ├── dashboard_home.html     # Dashboard overview
        ├── my_recipes.html         # List user's recipes
        ├── add_recipe.html         # Add new recipe form
        ├── edit_recipe.html        # Edit recipe form
        ├── my_comments.html        # List user's comments
        ├── manage_categories.html  # Manage recipe categories
        └── profile.html            # User profile management
```

## 📖 Routes Overview

### Public Routes (No Login Required)
- `/` - Home page with featured recipes
- `/register` - User registration
- `/login` - User login
- `/recipe/<id>` - View recipe details
- `/user/<username>` - View user's public profile
- `/category/<id>` - View recipes in category
- `/search?q=<query>` - Search recipes

### Dashboard Routes (Login Required)
- `/dashboard/` - Dashboard overview
- `/dashboard/profile` - User profile management
- `/dashboard/recipes` - List user's recipes
- `/dashboard/add-recipe` - Add new recipe
- `/dashboard/edit-recipe/<id>` - Edit recipe
- `/dashboard/delete-recipe/<id>` - Delete recipe
- `/dashboard/comments` - List user's comments
- `/dashboard/edit-comment/<id>` - Edit comment
- `/dashboard/delete-comment/<id>` - Delete comment
- `/dashboard/categories` - Manage categories
- `/dashboard/add-category` - Add category
- `/dashboard/delete-category/<id>` - Delete category

### Authentication Routes
- `/logout` - Logout user

## 🔒 Security Features

1. **Password Hashing** - Passwords hashed using werkzeug.security
2. **Session Management** - Secure Flask sessions
3. **CSRF Protection Ready** - Can be enabled with Flask-WTF
4. **Input Validation** - Server-side validation on all forms
5. **Authorization** - Users can only edit their own content
6. **SQL Injection Prevention** - Using SQLAlchemy ORM

## 📝 Form Validation

### Client-Side Validation (HTML5)
- Required fields
- Minimum/maximum length
- Email format
- Number ranges

### Server-Side Validation (Flask)
- Username uniqueness and length
- Email format and uniqueness
- Password matching
- Content length limits
- Recipe ingredient/instruction validation

## 🌐 Responsive Design

The website is fully responsive with breakpoints for:
- **Mobile** (< 576px)
- **Tablet** (576px - 768px)
- **Desktop** (> 768px)

Using Bootstrap 5 grid system and custom CSS media queries.

## 🎓 Learning Resources

This project is ideal for beginners learning:
- Flask web framework basics
- SQLAlchemy ORM and database relationships
- User authentication and authorization
- Form handling and validation
- Bootstrap responsive design
- Database modeling
- RESTful routing patterns
- Jinja2 templating

## 💡 Customization Ideas

1. **Add Email Verification** - Verify email addresses on registration
2. **Add Recipe Ratings** - Let users rate recipes (1-5 stars)
3. **Add Favorites** - Users can bookmark favorite recipes
4. **Add Admin Panel** - Site administration features
5. **Add Recipe Images** - Upload and display recipe photos
6. **Add Difficulty Level** - Mark recipes as easy, medium, or hard
7. **Add Nutritional Info** - Include calories, protein, etc.
8. **Add Social Features** - Follow users, see their activity
9. **Add Recipe Export** - Export recipes as PDF
10. **Add Dark Mode** - Toggle dark theme

## 📦 Dependencies

- **Flask 2.3.3** - Web framework
- **Flask-SQLAlchemy 3.0.5** - ORM
- **SQLAlchemy 2.0.21** - Database toolkit
- **werkzeug 2.3.7** - WSGI utilities and password hashing
- **python-dotenv 1.0.0** - Environment variables
- **Bootstrap 5.3.0** - CSS framework (CDN)
- **Font Awesome 6.4.0** - Icons (CDN)

## 🐛 Troubleshooting

### Issue: Database Lock Error
**Solution:** Delete the `recipe_sharing.db` file and restart the app.

### Issue: Port 5000 Already in Use
**Solution:** Change the port in `app.py` (last line: `port=5001`)

### Issue: Module Not Found
**Solution:** Make sure you've activated the virtual environment and installed requirements:
```bash
pip install -r requirements.txt
```

### Issue: Flash Messages Not Showing
**Solution:** Make sure session is configured correctly and browser cookies are enabled.

## 📚 Code Conventions

- **Routes:** Organized in blueprints for modularity
- **Models:** Clear relationships with cascade delete
- **Templates:** Jinja2 with inheritance and includes
- **Forms:** Server-side validation with helpful error messages
- **Comments:** Docstrings and inline comments throughout
- **Naming:** Descriptive names for functions and variables

## 🚀 Deployment

For production deployment:

1. Set `FLASK_ENV=production`
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Set up a proper database (PostgreSQL recommended)
4. Use environment variables for sensitive data
5. Enable HTTPS
6. Set up proper logging and monitoring
7. Configure CORS if needed
8. Add rate limiting
9. Enable CSRF protection
10. Use a proper database backup strategy

Example for Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Share improvements

## 📞 Support

For questions or issues:
1. Check the troubleshooting section
2. Review code comments and docstrings
3. Test with sample data first
4. Check browser console for errors

## 🎉 Happy Cooking & Coding!

Enjoy building and sharing recipes with RecipeShare!

---

**Created for:** Educational purposes and beginner developers learning Flask
**Version:** 1.0.0
**Last Updated:** 2024
