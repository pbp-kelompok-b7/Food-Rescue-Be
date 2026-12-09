from pathlib import Path

import environ

BASE_DIR = Path(__file__).resolve().parent.parent
env = environ.Env(
    DJANGO_DEBUG=(bool, True),
)
env_file = BASE_DIR / ".env"
if env_file.exists():
    environ.Env.read_env(env_file)

SECRET_KEY = env("DJANGO_SECRET_KEY", default="unsafe-development-key")
DEBUG = env("DJANGO_DEBUG")
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS", default=["127.0.0.1", "localhost"])

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "corsheaders",
    "shared",
    "accounts",
    "listings",
    "requests_app",
    "reservations",
    "pickups",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "common.authentication.PrivateResponseMiddleware",
]

ROOT_URLCONF = "config.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {
    "default": env.db("DATABASE_URL") if env("DATABASE_URL", default="") else (
        {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": env("POSTGRES_DB", default="food_rescue"),
            "USER": env("POSTGRES_USER", default="food_rescue"),
            "PASSWORD": env("POSTGRES_PASSWORD", default="change-me"),
            "HOST": env("POSTGRES_HOST", default="127.0.0.1"),
            "PORT": env("POSTGRES_PORT", default="5432"),
        }
    )
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Jakarta"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
AUTH_USER_MODEL = "accounts.User"
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["common.authentication.SessionCookieAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "DEFAULT_PAGINATION_CLASS": "common.pagination.ContractPagination",
    "PAGE_SIZE": 20,
    "DEFAULT_THROTTLE_CLASSES": ["common.authentication.ContractThrottle"],
    "NUM_PROXIES": env.int("TRUSTED_PROXY_COUNT", default=0),
    "EXCEPTION_HANDLER": "common.exceptions.exception_handler",
}
CORS_ALLOWED_ORIGINS = env.list("CORS_ALLOWED_ORIGINS", default=["http://localhost:5173"])
CSRF_TRUSTED_ORIGINS = env.list("CSRF_TRUSTED_ORIGINS", default=["http://localhost:5173"])
CORS_ALLOW_CREDENTIALS = True
CSRF_FAILURE_VIEW = "common.exceptions.csrf_failure"
GOOGLE_CLIENT_ID = env("GOOGLE_CLIENT_ID", default="")

SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "None" if not DEBUG else "Lax"
CSRF_COOKIE_SAMESITE = "None" if not DEBUG else "Lax"
# Operational defaults for contract section 10, overridable per deployment.
CONTRACT_THROTTLE_RATES = {
    "login": env("THROTTLE_LOGIN", default="10/min"),
    "google_login": env("THROTTLE_GOOGLE_LOGIN", default="10/min"),
    "location": env("THROTTLE_LOCATION", default="30/min"),
    "submission": env("THROTTLE_SUBMISSION", default="30/min"),
    "admin_write": env("THROTTLE_ADMIN_WRITE", default="30/min"),
}

# Operational cadence only; no worker starts with runserver.
EXPIRY_INTERVAL_SECONDS = env.float("EXPIRY_INTERVAL_SECONDS", default=60)

# Manual, user-triggered lookups only; provider traffic is gated in PostgreSQL.
LOCATION_SEARCH_ENABLED = env.bool("LOCATION_SEARCH_ENABLED", default=True)
LOCATION_SEARCH_URL = env("LOCATION_SEARCH_URL", default="https://photon.komoot.io/api/")
LOCATION_SEARCH_USER_AGENT = env(
    "LOCATION_SEARCH_USER_AGENT",
    default="FoodRescue/1.0 (+https://github.com/pbp-kelompok-b7/Food-Rescue-Be)",
)
LOCATION_SEARCH_TIMEOUT = env.float("LOCATION_SEARCH_TIMEOUT", default=10.0)
LOCATION_SEARCH_CACHE_TTL = env.int("LOCATION_SEARCH_CACHE_TTL", default=86400)
LOCATION_SEARCH_MIN_INTERVAL = env.float("LOCATION_SEARCH_MIN_INTERVAL", default=1.0)

# Use a persistent volume or configure Django's default storage in production.
MEDIA_ROOT = env("MEDIA_ROOT", default=str(BASE_DIR / "media"))
MEDIA_URL = "/api/v1/media/"
