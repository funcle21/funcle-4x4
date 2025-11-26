# Funcle 4x4 - Django E-Commerce Application

Professional catalog website with quote request system for Toyota Land Cruiser & 4x4 parts specialist in Nairobi, Kenya.

## 🚀 Features

- **Product Catalog**: Browse parts by category, Land Cruiser model, condition, and availability
- **Advanced Search & Filtering**: Find exactly what you need quickly
- **Quote Request System**: Submit quote requests for single or multiple parts
- **WhatsApp Integration**: Direct messaging for instant support
- **Responsive Design**: Mobile-first approach, works on all devices
- **Admin Dashboard**: Full product and order management
- **SEO Optimized**: Meta tags, semantic HTML, and accessibility features
- **Production Ready**: Security hardened, optimized for deployment
- **🆕 Inventory Optimization System**: Smart product positioning with visibility scoring (0-100 scale)
- **🆕 Smart Featured Products**: Automatically selected based on availability, popularity, and ratings
- **🆕 Urgency Indicators**: Visual badges for limited stock items with animations
- **🆕 Stock Level Visualization**: Progress bars showing product availability
- **🆕 Product Count Badges**: Category and model availability at a glance
- **🆕 Inventory Dashboard**: Analytics and monitoring tools for staff
- **🆕 Management Commands**: Automated inventory reporting and health checks

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **Database**: PostgreSQL (production) / SQLite (development)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Custom CSS with CSS Variables
- **Forms**: Django Crispy Forms with Bootstrap 5
- **Email**: SMTP (Gmail compatible)
- **Static Files**: WhiteNoise
- **Server**: Gunicorn

## 📋 Installation

### Prerequisites

- Python 3.10 or higher
- PostgreSQL (for production) or SQLite (for development)
- pip and virtualenv

### Step-by-Step Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "4 x 4"
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example file
   copy .env.example .env   # Windows
   cp .env.example .env     # Linux/Mac

   # Edit .env and add your settings
   # Generate secret key: python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

5. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Load sample data (optional)**
   ```bash
   python manage.py loaddata products/fixtures/initial_data.json
   ```

8. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

9. **Run development server**
   ```bash
   python manage.py runserver
   ```

10. **Access the application**
    - Website: http://127.0.0.1:8000/
    - Admin Panel: http://127.0.0.1:8000/admin/

## ⚙️ Configuration

### Environment Variables

Key environment variables in `.env`:

```env
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True  # Set to False in production
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com

# Database
DB_NAME=funcle4x4_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
EMAIL_USE_TLS=True

# WhatsApp
WHATSAPP_NUMBER=254712345678
```

### Django Settings

The project uses split settings:
- `funcle_4x4/settings/base.py` - Common settings
- `funcle_4x4/settings/development.py` - Development settings
- `funcle_4x4/settings/production.py` - Production settings

Default: Development settings are active. For production:
```python
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'funcle_4x4.settings.production')
```

## 🚢 Deployment

### Production Checklist

1. **Update settings**:
   - Set `DEBUG=False`
   - Add your domain to `ALLOWED_HOSTS`
   - Use PostgreSQL database
   - Configure email backend

2. **Security**:
   - Generate a strong `SECRET_KEY`
   - Enable HTTPS redirects
   - Set secure cookies

3. **Static files**:
   ```bash
   python manage.py collectstatic --noinput
   ```

4. **Run with Gunicorn**:
   ```bash
   gunicorn funcle_4x4.wsgi:application --bind 0.0.0.0:8000
   ```

5. **Set up Nginx** (reverse proxy):
   ```nginx
   server {
       listen 80;
       server_name yourdomain.com;

       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }

       location /static/ {
           alias /path/to/staticfiles/;
       }

       location /media/ {
           alias /path/to/media/;
       }
   }
   ```

## 📁 Project Structure

```
4 x 4/
├── apps/
│   ├── core/           # Homepage, about, services
│   ├── products/       # Product catalog
│   └── contact/        # Contact forms & quotes
├── funcle_4x4/
│   ├── settings/       # Split settings
│   ├── urls.py         # Main URL config
│   └── wsgi.py         # WSGI application
├── static/
│   ├── css/            # Stylesheets
│   ├── js/             # JavaScript
│   └── images/         # Static images
├── templates/
│   ├── base.html       # Base template
│   ├── core/           # Core app templates
│   ├── products/       # Product templates
│   ├── contact/        # Contact templates
│   ├── includes/       # Reusable components
│   └── errors/         # Error pages
├── media/              # User uploads
├── manage.py           # Django management
├── requirements.txt    # Dependencies
└── .env.example        # Environment template
```

## 👨‍💼 Admin Access

### Default Admin Interface

Access at: `/admin/`

### Admin Features:
- Product management (CRUD operations)
- Category management
- Land Cruiser model management
- Quote request tracking
- Contact message management
- User management

### Recommended First Steps:
1. Add Categories (Engine, Suspension, Body, etc.)
2. Add Land Cruiser Models (TX, V8, TZG, 70 Series, etc.)
3. Add Products with SKUs and images
4. Set featured products for homepage

## 📚 Usage Guide

### Inventory Optimization System

The application includes an advanced inventory positioning system that automatically optimizes product visibility based on multiple factors.

#### Visibility Score Calculation

Each product receives a visibility score (0-100) based on:
- **Featured Status** (100 points): Is the product marked as featured?
- **Stock Availability** (50 points): In stock vs. on order vs. quote only vs. out of stock
- **Popularity** (30 points): Sales count and view metrics
- **Ratings** (50 points): Product rating from customers
- **Urgency** (20 points): Low stock alerts

Formula: `(featured*100 + stock*50 + popularity*30 + rating*50 + urgency*20) / 250 * 100`

#### Featured Products Display

The homepage automatically displays:
- **6 Featured Products** - Highest visibility scores
- **Urgency Badges** - "⚡ Limited Stock" for urgent items
- **Stock Indicators** - Progress bars showing availability
- **Stock Labels** - ✓ In Stock, ⚠ Limited, 📅 Pre-Order, ❌ Out of Stock

#### Management Commands

```bash
# View inventory health report
python manage.py inventory_report

# Export report to JSON
python manage.py inventory_report --export
```

#### Dashboard Access

Staff can monitor inventory through:
- Admin dashboard for detailed product management
- Inventory report commands for health checks
- Visual indicators on the homepage for quick assessment

For detailed inventory documentation, see:
- `INVENTORY_OPTIMIZATION_GUIDE.md` - Complete API reference
- `INVENTORY_QUICK_REFERENCE.md` - Quick start guide
- `INVENTORY_IMPLEMENTATION_COMPLETE.md` - Technical details

## 🎨 Customization

### Brand Colors

Edit CSS variables in `static/css/base.css`:
```css
:root {
    --color-primary-black: #000000;
    --color-toyota-red: #d32f2f;
    --color-bronze: #c9a961;
    --color-light-gray: #f5f5f5;
}
```

### Logo

Replace text logo in `templates/includes/navbar.html` with an image:
```html
<img src="{% static 'images/logo.png' %}" alt="Funcle 4x4">
```

## 🚀 Deployment

### GitHub Pages
This project is configured for GitHub Pages with Jekyll. The site is automatically built and deployed on each push to the main branch.

**GitHub Pages URL**: https://funcle21.github.io/funcle-4x4/

### Production Deployment

The Django application can be deployed to:
- **Heroku** (Recommended for quick setup - 5 minutes)
- **PythonAnywhere** (Easiest to manage - $5/month)
- **DigitalOcean** (Full control - $4+/month)
- **AWS/Azure** (Enterprise solutions)

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

### Continuous Integration

GitHub Actions automatically:
- Runs tests on every push
- Checks code quality with flake8
- Validates Django migrations
- Builds GitHub Pages on main branch

See [.github/workflows](.github/workflows) for workflow definitions.

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for:
- Development setup instructions
- Coding standards and conventions
- Testing guidelines
- Pull request process

### Quick Start for Contributors

```bash
# Clone and setup
git clone https://github.com/funcle21/funcle-4x4.git
cd funcle-4x4
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure and run
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 📞 Support

For support, contact:
- Email: info@funcle4x4.com
- Phone: +254 712 345 678
- WhatsApp: +254 712 345 678

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Icons
- Font Awesome
- The Django Community

---

**Version**: 1.0.0  
**Last Updated**: October 2024  
**Author**: Funcle 4x4 Development Team
