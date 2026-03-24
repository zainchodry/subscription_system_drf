# subscription_system_drf

A Django REST Framework based subscription management system.

## 🌟 Project Overview

This monorepo includes apps for accounts, content, dashboard, interactions, profiles, and subscriptions, using Django and DRF for authentication, content access, and subscription flow.

## 📁 Project Structure

- `accounts/` - user account registration, auth, profile operations
- `content/` - content catalog and access control
- `dashboard/` - admin/internal reporting endpoints
- `interactions/` - user engagement and tracking
- `profiles/` - user profile data and updates
- `subscriptions/` - plans, purchases, access rules
- `subscription/` - project settings, root URLs, ASGI/WGSI

## 🛠️ Prerequisites

- Python 3.10+ (or compatible)
- pip
- virtualenv (recommended)

## 🧩 Setup

```bash
git clone <repo_url>
cd subscription_system_drf
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

If `requirements.txt` is missing, install minimum:

```bash
pip install django djangorestframework
```

## ⚙️ Configuration

Edit `subscription/settings.py`:

- `SECRET_KEY` (never commit secrets)
- `DEBUG = False` for prod
- `ALLOWED_HOSTS = ["yourdomain.com"]`

Local dev:

```python
DEBUG = True
ALLOWED_HOSTS = ["*"]
```

## 🗄️ Database Migration

```bash
python manage.py migrate
```

Optional manual fixtures load:

```bash
python manage.py loaddata fixtures/*.json
```

## 🚀 Run Server

```bash
python manage.py runserver
```

## 🧪 Tests

```bash
python manage.py test
```

## 🔗 API Endpoints

Verify current paths in the app `urls.py` files. Typical endpoints might include:

- `/api/auth/login/`
- `/api/auth/register/`
- `/api/subscriptions/`
- `/api/content/`

## 📦 Deployment

1. Set `DEBUG=False`.
2. Ensure environment vars for DB and `SECRET_KEY`.
3. Run `python manage.py migrate`.
4. Collect static files: `python manage.py collectstatic --noinput`.
5. Run via Gunicorn/Uvicorn/Daphne behind a reverse proxy.

## 🤝 Contributing

- Fork repository
- Create branch `feature/xxx`
- Run tests and linting
- Open PR with summary and tests

## 📄 Troubleshooting

- Check `python manage.py check` for Django errors
- Inspect logs in console and server output
- Use `python manage.py shell` for quick DB checks
