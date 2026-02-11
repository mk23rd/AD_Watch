"""Django settings for the ADWatch backend."""

from pathlib import Path

import environ

BASE_DIR = Path(__file__).resolve().parent.parent

# Typed environment variables with defaults.
env = environ.Env(
    DEBUG=(bool, False),
    LDAP_USE_SSL=(bool, False),
    LDAP_STARTTLS=(bool, False),
    LDAP_PAGE_SIZE=(int, 500),
    LDAP_CONNECT_TIMEOUT=(int, 10),
)

# Load environment variables from .env at project root.
environ.Env.read_env(BASE_DIR / ".env")

SECRET_KEY = env("SECRET_KEY")
DEBUG = env("DEBUG")
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["localhost", "127.0.0.1"])

# Django and third-party apps, plus local apps.
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "corsheaders",
    "drf_spectacular",
    "collectors",
    "users",
    "computers",
    "groups",
    "gpo",
    "security",
    "audit",
    "reports",
]

# Request/response middleware stack.
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "adwatch_backend.urls"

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

WSGI_APPLICATION = "adwatch_backend.wsgi.application"

# Database configuration pulled from environment.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("DB_NAME"),
        "USER": env("DB_USER"),
        "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST"),
        "PORT": env("DB_PORT"),
    }
}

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

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# DRF schema generation settings.
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

# OpenAPI metadata used by the docs endpoint.
SPECTACULAR_SETTINGS = {
    "TITLE": "ADWatch API",
    "DESCRIPTION": "Active Directory Reporting Webapp API",
    "VERSION": "1.0.0",
}

# Allow explicit CORS origins or fallback to permissive in debug.
CORS_ALLOWED_ORIGINS = env.list("CORS_ALLOWED_ORIGINS", default=[])
CORS_ALLOW_ALL_ORIGINS = DEBUG and not CORS_ALLOWED_ORIGINS

# LDAP connection and paging settings.
LDAP_SERVER_URI = env("LDAP_SERVER_URI")
LDAP_BIND_DN = env("LDAP_BIND_DN")
LDAP_BIND_PASSWORD = env("LDAP_BIND_PASSWORD")
LDAP_BASE_DN = env("LDAP_BASE_DN")
LDAP_USE_SSL = env("LDAP_USE_SSL")
LDAP_STARTTLS = env("LDAP_STARTTLS")
LDAP_PAGE_SIZE = env("LDAP_PAGE_SIZE")
LDAP_CONNECT_TIMEOUT = env("LDAP_CONNECT_TIMEOUT")

# Celery configuration for background jobs.
CELERY_BROKER_URL = env("CELERY_BROKER_URL", default="redis://localhost:6379/0")
CELERY_RESULT_BACKEND = env("CELERY_RESULT_BACKEND", default="redis://localhost:6379/1")
CELERY_TASK_TRACK_STARTED = True
CELERY_TASK_TIME_LIMIT = 60 * 60
