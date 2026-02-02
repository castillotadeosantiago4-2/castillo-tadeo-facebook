

from pathlib import Path
import os
import environ


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

config = environ.Env()
environ.Env.read_env(os.path.join(BASE_DIR, ".env"))



# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "django-insecure-mcomeix_^82for8zuh8zqs3k#=*axqk%48kv-l-43_m--ocb5)"

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = [
    config('host'),
    "127.0.0.1",
    "localhost",
]


# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Aplicaciones de terceros:
    'rest_framework',                # Django REST Framework (para APIs)
    'corsheaders',                   # Manejo de CORS para peticiones externas
    
    # Nuestra aplicación personalizada:
    'social_app',                    # App que creamos para Facebook

    
]

# Asegúrate de que CorsMiddleware esté ANTES de CommonMiddleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # ← Agregar CORS
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
# CONFIGURACIÓN DE CORS (permitir peticiones desde otros dominios)
CORS_ALLOWED_ORIGINS = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    config('host'),
   
]

ROOT_URLCONF = "facebook_integration.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "facebook_integration.wsgi.application"


# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    'default': {
        # Motor de base de datos (MySQL)
        'ENGINE': 'django.db.backends.mysql',
        
        # Nombre de la base de datos que creamos
        'NAME': config('DB_NAME'),
        
        # Usuario de MySQL (por defecto 'root')
        'USER': config('DB_USER'),
        
        # Contraseña de MySQL (CAMBIA ESTO por tu contraseña real)
        'PASSWORD': config('DB_PASSWORD'),
        
        # Servidor donde está MySQL (local)
        'HOST': config('DB_HOST'),
        
        # Puerto por defecto de MySQL
        'PORT': config('DB_PORT'),
        
        # Opciones adicionales para el conector
        'OPTIONS': {
            'charset': 'utf8mb4',  # Soporte completo de Unicode
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",  # Validación estricta
        },
    }
}


# Password validation
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = "es-mx"

TIME_ZONE = "America/hermosillo"

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = "static/"

# Default primary key field type
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
# Configuraciones de Facebook
FACEBOOK_APP_ID = config('FACEBOOK_APP_ID')  # ← Reemplaza con
FACEBOOK_APP_SECRET = config('FACEBOOK_APP_SECRET')  # ← Reemplaza con
FACEBOOK_REDIRECT_URI = config('FACEBOOK_REDIRECT_URI')  # ← Reemplaza con tu URI de redirección real