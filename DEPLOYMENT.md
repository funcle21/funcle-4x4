# Production Deployment Guide - Funcle 4x4

## 🎯 Pre-Deployment Checklist

- [ ] All features tested locally
- [ ] Database backup created
- [ ] Environment variables configured
- [ ] Static files collected
- [ ] Debug mode disabled
- [ ] Secret key regenerated
- [ ] Allowed hosts configured
- [ ] Email settings verified
- [ ] SSL certificate ready

## 🚀 Deployment Options

### Option 1: VPS/Cloud Server (Recommended)

#### Prerequisites
- Ubuntu 20.04+ server
- Root or sudo access
- Domain name (optional but recommended)

#### Step 1: Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install python3-pip python3-venv nginx postgresql postgresql-contrib -y

# Install Git
sudo apt install git -y
```

#### Step 2: PostgreSQL Setup

```bash
# Access PostgreSQL
sudo -u postgres psql

# Create database and user
CREATE DATABASE funcle4x4_db;
CREATE USER funcle4x4_user WITH PASSWORD 'your_strong_password';
ALTER ROLE funcle4x4_user SET client_encoding TO 'utf8';
ALTER ROLE funcle4x4_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE funcle4x4_user SET timezone TO 'Africa/Nairobi';
GRANT ALL PRIVILEGES ON DATABASE funcle4x4_db TO funcle4x4_user;
\q
```

#### Step 3: Clone and Setup Project

```bash
# Create project directory
sudo mkdir -p /var/www/funcle4x4
cd /var/www/funcle4x4

# Clone repository (or upload files via SFTP)
git clone <your-repo-url> .

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn psycopg2-binary
```

#### Step 4: Configure Environment

```bash
# Create .env file
nano .env
```

Add production settings:
```env
SECRET_KEY=<generate-new-secret-key>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com,server-ip

DB_NAME=funcle4x4_db
DB_USER=funcle4x4_user
DB_PASSWORD=your_strong_password
DB_HOST=localhost
DB_PORT=5432

EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
EMAIL_USE_TLS=True

WHATSAPP_NUMBER=254712345678
```

#### Step 5: Django Setup

```bash
# Set production settings
export DJANGO_SETTINGS_MODULE=funcle_4x4.settings.production

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Set permissions
sudo chown -R www-data:www-data /var/www/funcle4x4
sudo chmod -R 755 /var/www/funcle4x4
```

#### Step 6: Gunicorn Setup

Create systemd service file:
```bash
sudo nano /etc/systemd/system/funcle4x4.service
```

Add:
```ini
[Unit]
Description=Funcle 4x4 Gunicorn daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/funcle4x4
Environment="DJANGO_SETTINGS_MODULE=funcle_4x4.settings.production"
ExecStart=/var/www/funcle4x4/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/var/www/funcle4x4/funcle4x4.sock \
    --access-logfile /var/www/funcle4x4/logs/gunicorn-access.log \
    --error-logfile /var/www/funcle4x4/logs/gunicorn-error.log \
    funcle_4x4.wsgi:application

[Install]
WantedBy=multi-user.target
```

Create log directory:
```bash
sudo mkdir -p /var/www/funcle4x4/logs
sudo chown -R www-data:www-data /var/www/funcle4x4/logs
```

Start Gunicorn:
```bash
sudo systemctl start funcle4x4
sudo systemctl enable funcle4x4
sudo systemctl status funcle4x4
```

#### Step 7: Nginx Configuration

```bash
sudo nano /etc/nginx/sites-available/funcle4x4
```

Add:
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    client_max_body_size 10M;

    location = /favicon.ico {
        access_log off;
        log_not_found off;
    }

    location /static/ {
        alias /var/www/funcle4x4/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /media/ {
        alias /var/www/funcle4x4/media/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/funcle4x4/funcle4x4.sock;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Host $host;
        proxy_redirect off;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/funcle4x4 /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### Step 8: SSL Certificate (Let's Encrypt)

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx -y

# Get certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal (already setup by certbot)
sudo systemctl status certbot.timer
```

### Option 2: Heroku Deployment

#### Prerequisites
- Heroku account
- Heroku CLI installed

#### Steps

```bash
# Login to Heroku
heroku login

# Create app
heroku create funcle4x4

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Set environment variables
heroku config:set SECRET_KEY='your-secret-key'
heroku config:set DEBUG=False
heroku config:set ALLOWED_HOSTS='funcle4x4.herokuapp.com'
heroku config:set DJANGO_SETTINGS_MODULE=funcle_4x4.settings.production

# Deploy
git push heroku main

# Run migrations
heroku run python manage.py migrate

# Create superuser
heroku run python manage.py createsuperuser

# Collect static files (automatic with WhiteNoise)
```

### Option 3: DigitalOcean App Platform

1. Connect your GitHub repository
2. Select Django as the app type
3. Configure environment variables
4. Add PostgreSQL database
5. Deploy

## 🔒 Security Hardening

### 1. Firewall Setup (UFW)

```bash
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

### 2. Fail2Ban (Brute Force Protection)

```bash
sudo apt install fail2ban -y
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

### 3. Regular Updates

```bash
# Create update script
sudo nano /usr/local/bin/update-funcle4x4.sh
```

Add:
```bash
#!/bin/bash
cd /var/www/funcle4x4
source venv/bin/activate
git pull origin main
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart funcle4x4
```

Make executable:
```bash
sudo chmod +x /usr/local/bin/update-funcle4x4.sh
```

## 📊 Monitoring

### 1. Application Logs

```bash
# Gunicorn logs
tail -f /var/www/funcle4x4/logs/gunicorn-error.log

# Django logs
tail -f /var/www/funcle4x4/logs/django_errors.log

# Nginx logs
sudo tail -f /var/log/nginx/error.log
```

### 2. Server Monitoring

Install monitoring tools:
```bash
# htop for system monitoring
sudo apt install htop -y

# Check resource usage
htop
```

### 3. Database Backups

Create backup script:
```bash
sudo nano /usr/local/bin/backup-funcle4x4.sh
```

Add:
```bash
#!/bin/bash
BACKUP_DIR="/var/backups/funcle4x4"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Database backup
pg_dump -U funcle4x4_user funcle4x4_db > $BACKUP_DIR/db_$DATE.sql

# Media files backup
tar -czf $BACKUP_DIR/media_$DATE.tar.gz /var/www/funcle4x4/media/

# Keep only last 7 days
find $BACKUP_DIR -type f -mtime +7 -delete
```

Make executable and schedule:
```bash
sudo chmod +x /usr/local/bin/backup-funcle4x4.sh

# Add to crontab (daily at 2 AM)
sudo crontab -e
# Add: 0 2 * * * /usr/local/bin/backup-funcle4x4.sh
```

## 🔄 Deployment Workflow

### For Updates

```bash
# 1. On local machine: commit changes
git add .
git commit -m "Your update message"
git push origin main

# 2. On server: pull and deploy
cd /var/www/funcle4x4
source venv/bin/activate
git pull origin main
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart funcle4x4
```

## 🆘 Troubleshooting

### Issue: 502 Bad Gateway

**Check:**
```bash
sudo systemctl status funcle4x4
sudo journalctl -u funcle4x4 -n 50
```

**Fix:**
```bash
sudo systemctl restart funcle4x4
sudo systemctl restart nginx
```

### Issue: Static files not loading

**Fix:**
```bash
python manage.py collectstatic --noinput
sudo systemctl restart funcle4x4
```

### Issue: Database connection error

**Check:**
```bash
sudo systemctl status postgresql
sudo -u postgres psql -c "\l"
```

## 📞 Post-Deployment

1. **Test all functionality:**
   - Homepage loads
   - Products display
   - Search works
   - Quote requests submit
   - Email notifications send
   - Admin panel accessible

2. **Configure monitoring:**
   - Setup uptime monitoring (UptimeRobot, Pingdom)
   - Configure error tracking (Sentry)
   - Enable analytics (Google Analytics)

3. **SEO Setup:**
   - Submit sitemap to Google Search Console
   - Setup Google My Business
   - Configure social media meta tags

4. **Performance:**
   - Enable Cloudflare (optional)
   - Configure caching
   - Optimize images

---

**Your Funcle 4x4 e-commerce platform is now live!** 🎉
