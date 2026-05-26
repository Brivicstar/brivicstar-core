from pathlib import Path

# 1. Base Directory Configuration
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Core Security Settings (Development Mode)
SECRET_KEY = 'django-insecure-brivicstar-core-enterprise-key-2026'
DEBUG = True
ALLOWED_HOSTS = ['*']

# 3. Application Definition (Your Unified Business Framework)
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third-Party Extensions
    'rest_framework',
    
    # Your Core Business Arms
    'accounts',
    'nextgen_b2b',
    'tem_academy',
    'skillsnack',
]

# 4. Global Request/Response Processing (Middleware)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# 5. Routing and Templates Layout
ROOT_URLCONF = 'brivicstar_core.urls'
WSGI_APPLICATION = 'brivicstar_core.wsgi.application'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# 6. Central Database Engine Setup (SQLite3 for lightweight execution)
# 6. Central Database Engine Setup (Standard Django 6.0 format)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 7. User Custom Overrides
AUTH_USER_MODEL = 'accounts.User'

# 8. Password Validation Security
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# 9. Localization & Regional Time Standards
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Lagos'
USE_I18N = True
USE_TZ = True

# 10. Static Assets
STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'