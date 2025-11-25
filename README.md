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

### Adding Products

1. Log into admin panel
2. Navigate to Products > Products > Add Product
3. Fill in required fields:
   - Name, SKU, Category
   - Description, Condition, Price
   - Select compatible models
   - Upload main image
4. Mark as "Featured" for homepage display
5. Save

### Managing Quotes

1. View quote requests in admin under Contact > Quote Requests
2. Each quote shows:
   - Customer info
   - Vehicle model
   - Requested items with quantities
   - Status (New, In Progress, Quoted, Closed)
3. Update status as you process requests

### Email Notifications

Quote requests and contact messages trigger email notifications to the admin email configured in settings.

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

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/NewFeature`)
3. Commit changes (`git commit -m 'Add NewFeature'`)
4. Push to branch (`git push origin feature/NewFeature`)
5. Open a Pull Request

## 📄 License

This project is proprietary software. All rights reserved.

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
