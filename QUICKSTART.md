# Quick Start Guide - Funcle 4x4

## 🚀 Get Started in 5 Minutes

### Step 1: Install Python Dependencies

```bash
# Activate virtual environment (if not already active)
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install all requirements
pip install -r requirements.txt
```

### Step 2: Configure Environment

```bash
# Create .env file from example
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac

# Generate a secret key
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# Copy the generated key and add it to .env file
# Edit .env and set your SECRET_KEY and other settings
```

### Step 3: Setup Database

```bash
# Run migrations to create database tables
python manage.py makemigrations
python manage.py migrate

# Create admin superuser
python manage.py createsuperuser
# Follow prompts to set username, email, and password
```

### Step 4: Load Sample Data

```bash
# Load initial product data (categories, models, sample products)
python manage.py loaddata apps/products/fixtures/initial_data.json
```

### Step 5: Run Development Server

```bash
# Start the server
python manage.py runserver

# Access the site at:
# Frontend: http://127.0.0.1:8000/
# Admin: http://127.0.0.1:8000/admin/
```

## 📝 Next Steps

### 1. Customize Your Site

#### Add Your Logo
- Place your logo image in `static/images/`
- Update `templates/includes/navbar.html` to use your logo

#### Update Contact Information
- Edit `.env` to set your WhatsApp number
- Update business info in `apps/core/views.py` (ContactView)

#### Customize Colors
- Edit `static/css/base.css` CSS variables
- Change brand colors to match your identity

### 2. Add Products

1. Login to admin: http://127.0.0.1:8000/admin/
2. Navigate to "Products" → "Add Product"
3. Fill in product details:
   - Name, SKU, Category
   - Description, Price, Condition
   - Upload main image
   - Select compatible Land Cruiser models
4. Check "Is featured" to show on homepage
5. Save

### 3. Configure Email

For quote and contact notifications:

1. Get Gmail app password:
   - Go to Google Account → Security
   - Enable 2-Factor Authentication
   - Generate App Password
   
2. Update `.env`:
   ```env
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

### 4. Test the Application

**Test Homepage:**
- http://127.0.0.1:8000/
- Verify featured products display
- Check categories and models

**Test Product Listing:**
- http://127.0.0.1:8000/products/
- Try search and filters
- Click on a product

**Test Quote Request:**
- http://127.0.0.1:8000/quote/
- Fill form and submit
- Check admin for new quote request

**Test Contact Form:**
- http://127.0.0.1:8000/contact/
- Submit a message
- Verify email notification (if configured)

## 🛠️ Common Commands

### Development

```bash
# Run server
python manage.py runserver

# Create new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic
```

### Database

```bash
# Reset database (careful!)
python manage.py flush

# Load fixtures
python manage.py loaddata apps/products/fixtures/initial_data.json

# Dump data to fixture
python manage.py dumpdata products --indent 2 > apps/products/fixtures/backup.json
```

### Shell

```bash
# Django shell
python manage.py shell

# Example: Create a product
>>> from apps.products.models import Product, Category
>>> category = Category.objects.first()
>>> product = Product.objects.create(
...     name="Test Product",
...     slug="test-product",
...     sku="TEST-001",
...     category=category,
...     description="Test description",
...     condition="new_oem",
...     price=1000,
...     availability="in_stock"
... )
```

## 🐛 Troubleshooting

### Issue: Static files not loading

**Solution:**
```bash
python manage.py collectstatic
# Make sure DEBUG=True in development
```

### Issue: Database errors

**Solution:**
```bash
# Delete migrations and database
# Then recreate
python manage.py makemigrations
python manage.py migrate
```

### Issue: Import errors

**Solution:**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: WhatsApp button not working

**Solution:**
- Check `WHATSAPP_NUMBER` in `.env`
- Format should be: 254712345678 (no + or spaces)

## 📚 Additional Resources

### File Structure
```
apps/
  core/       - Homepage, about, services
  products/   - Product catalog
  contact/    - Contact & quote forms

templates/
  base.html   - Main layout
  core/       - Core pages
  products/   - Product pages
  contact/    - Contact pages

static/
  css/        - Stylesheets
  js/         - JavaScript
  images/     - Images
```

### Key URLs
- Homepage: `/`
- Products: `/products/`
- Product Detail: `/products/<slug>/`
- Contact: `/contact/`
- Quote Request: `/quote/`
- Admin: `/admin/`

### Admin Credentials
Use the superuser credentials you created in Step 3.

## 🎯 Production Deployment

When ready to deploy:

1. **Update settings:**
   - Set `DEBUG=False` in `.env`
   - Add your domain to `ALLOWED_HOSTS`
   - Use PostgreSQL instead of SQLite

2. **Security:**
   - Generate new `SECRET_KEY`
   - Enable HTTPS
   - Set secure cookies

3. **Static files:**
   ```bash
   python manage.py collectstatic --noinput
   ```

4. **Run with Gunicorn:**
   ```bash
   gunicorn funcle_4x4.wsgi:application
   ```

See `README.md` for full deployment guide.

## 💡 Tips

1. **Regular backups:** Export your data regularly
   ```bash
   python manage.py dumpdata > backup.json
   ```

2. **Test before deploying:** Always test changes locally first

3. **Monitor logs:** Check Django logs for errors

4. **Keep dependencies updated:** Regularly update `requirements.txt`

## 🆘 Need Help?

- Check `README.md` for detailed documentation
- Review Django documentation: https://docs.djangoproject.com/
- Check error logs in console

---

**Ready to customize and deploy your Land Cruiser parts catalog!** 🚙
