# RecipeShare - Quick Start Guide

## ⚡ Get Started in 5 Minutes

### Step 1: Setup Python Environment
```bash
# Navigate to project directory
cd recipe-sharing-website

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy example environment file
cp .env.example .env

# Edit .env file and set SECRET_KEY to something like:
# SECRET_KEY=my-secret-key-1234567890123456789012
```

### Step 4: Create Database with Sample Data
```bash
python -c "
from app import app, db
from models import User, Category, Recipe, Comment

with app.app_context():
    # Create tables
    db.create_all()
    
    # Add sample categories
    categories = [
        Category(name='Vegetarian', description='Plant-based recipes'),
        Category(name='Vegan', description='100% plant-based'),
        Category(name='Quick & Easy', description='Ready in 30 minutes or less'),
        Category(name='Desserts', description='Sweet treats'),
        Category(name='Main Course', description='Hearty main dishes'),
        Category(name='Breakfast', description='Morning meals'),
    ]
    
    for cat in categories:
        db.session.add(cat)
    
    db.session.commit()
    print('✅ Database created and sample data added!')
"
```

### Step 5: Run the Application
```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 6: Open in Browser
Open your browser and go to: **http://localhost:5000**

---

## 🧪 Test the Application

### Create a Test Account

1. Click **Register** button
2. Fill in the form:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `password123`
3. Click **Create Account**

### Login
1. Click **Login** button
2. Enter:
   - Username: `testuser`
   - Password: `password123`
3. Click **Log In**

### Add a Recipe

1. Go to **Dashboard** → **Add Recipe**
2. Fill in the form:
   - **Title:** Chocolate Chip Cookies
   - **Description:** Delicious homemade cookies
   - **Ingredients:** (one per line)
     ```
     2 cups flour
     1 cup sugar
     1 cup butter
     2 eggs
     2 cups chocolate chips
     ```
   - **Instructions:** (one per line)
     ```
     1. Preheat oven to 350°F
     2. Mix butter and sugar
     3. Add eggs and flour
     4. Stir in chocolate chips
     5. Bake for 10-12 minutes
     ```
   - **Prep Time:** 15 (minutes)
   - **Cook Time:** 12 (minutes)
   - **Servings:** 24
   - **Categories:** Check "Desserts"
3. Click **Add Recipe**

### View Your Recipe

1. Go to **Home** page
2. Click **View Recipe** on your recipe card
3. See your recipe with full details
4. You can edit or delete it using the buttons at the bottom

### Add a Comment

1. On the recipe page, scroll down to comments section
2. Enter your comment in the text area
3. Click **Post Comment**

### Explore More

- **Search Recipes:** Use the search bar on the home page
- **Filter by Category:** Select a category from the dropdown
- **View User Profile:** Click on a username to see their recipes
- **Manage Categories:** Go to Dashboard → Categories
- **Update Profile:** Go to Dashboard → Profile

---

## 📱 Features Quick Reference

| Feature | Location | Notes |
|---------|----------|-------|
| Add Recipe | Dashboard → Add Recipe | Requires login |
| Edit Recipe | My Recipes → Edit | Owner only |
| Delete Recipe | My Recipes → Delete | Owner only |
| View Recipes | Home page | Public |
| Search Recipes | Home page search bar | Public |
| Filter by Category | Home page dropdown | Public |
| Add Comment | Recipe detail page | Requires login |
| Edit Comment | My Comments | Owner only |
| Delete Comment | My Comments | Owner only |
| Update Profile | Dashboard → Profile | Requires login |
| Change Password | Dashboard → Profile | Requires login |
| Manage Categories | Dashboard → Categories | Requires login |

---

## 🎨 Customize Colors

To change the color scheme, edit `templates/base.html`:

Find the `:root` CSS variables section (around line 40):

```css
:root {
    /* Primary Colors */
    --primary-dark: #5c4033;      /* Deep Brown */
    --primary-medium: #8b6f47;    /* Medium Brown */
    --primary-light: #d4a574;     /* Light Brown */
    --primary-accent: #c99a6e;    /* Warm Tan */
    
    /* ... other colors ... */
}
```

Change these hex codes to your preferred colors.

---

## 🐛 Common Issues & Solutions

### Issue: "Port 5000 is already in use"
```bash
# Change port in app.py (last line)
# Change from: app.run(debug=True, host='0.0.0.0', port=5000)
# To:          app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: "ModuleNotFoundError: No module named 'flask'"
```bash
# Make sure virtual environment is activated
# Then reinstall dependencies:
pip install -r requirements.txt
```

### Issue: "Database is locked"
```bash
# Delete the database file
rm recipe_sharing.db
# Or on Windows:
del recipe_sharing.db
# Then restart the app (it will create a new one)
```

### Issue: Flash messages not disappearing
- Check browser's JavaScript console for errors
- Ensure cookies are enabled in your browser

---

## 📚 Project Structure Overview

```
recipe-sharing-website/
├── app.py                 ← Main application
├── models.py              ← Database models
├── requirements.txt       ← Dependencies
├── README.md             ← Full documentation
├── QUICKSTART.md         ← This file
│
├── routes/               ← URL routes
│   ├── auth.py          ← Login/Register
│   ├── main.py          ← Public pages
│   └── dashboard.py     ← User dashboard
│
└── templates/           ← HTML pages
    ├── base.html        ← Main template
    ├── index.html       ← Home page
    ├── register.html    ← Sign up
    ├── login.html       ← Login
    ├── recipe_detail.html ← Recipe page
    └── dashboard/       ← User area
```

---

## 🚀 Next Steps

1. ✅ Run the app and explore
2. ✅ Create test accounts and recipes
3. ✅ Test all features
4. ✅ Customize colors and text
5. ✅ Add your own data
6. ✅ Deploy to hosting (Heroku, PythonAnywhere, etc.)

---

## 💡 Tips for Learning

- **Understand the Code:** Open each file and read the comments
- **Modify & Experiment:** Change things and see what happens
- **Check the Database:** Use the Python shell to query data
- **Read the Docstrings:** Functions have detailed explanations
- **Try the Forms:** Test validation with different inputs

---

## 🆘 Need Help?

1. **Check README.md** - Comprehensive documentation
2. **Review Code Comments** - Detailed explanations throughout
3. **Test with Sample Data** - Create test recipes and users
4. **Check Browser Console** - Look for JavaScript errors
5. **Read Error Messages** - Flask provides detailed error info

---

## 🎉 You're All Set!

Your RecipeShare application is ready to use. Have fun building and sharing recipes!

**Happy Cooking! 👨‍🍳👩‍🍳**
