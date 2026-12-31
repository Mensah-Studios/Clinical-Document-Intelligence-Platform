from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DEBUG = os.environ.get("DEBUG") == "True"
ENVIRONMENT = os.environ.get("ENVIRONMENT")

SECRET_KEY = os.environ.get("SECRET_KEY")

BASE_URL = os.environ.get("BASE_URL")

ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS").split(",") if os.environ.get("ALLOWED_HOSTS") else []

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'corsheaders',
    'rest_framework',
    'central.apps.CentralConfig'
]

CORS_ALLOWED_ORIGINS = os.environ.get("CORS_ALLOWED_ORIGINS", "").split(",")
CSRF_TRUSTED_ORIGINS = os.environ.get("CSRF_TRUSTED_ORIGINS", "").split(",")

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication'
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '8000/day',
        'user': '15/min'
    },
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ]
}

if DEBUG:
    REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"].append('rest_framework.renderers.BrowsableAPIRenderer')

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'api.urls'

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [Path(BASE_DIR / "../Templates").resolve().__str__()],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.media"
            ],
        },
    },
]
WSGI_APPLICATION = 'api.wsgi.application'

DATABASES = {
    "default": {
      "ENGINE": os.environ.get("DB_ENGINE"),
      "HOST": os.environ.get("DB_HOST"),
      "NAME": os.environ.get("DB_NAME"),
      "USER": os.environ.get("DB_USER"),
      "PASSWORD": os.environ.get("DB_PASSWORD"),
      "PORT": os.environ.get("DB_PORT"),
      "CONN_HEALTH_CHECKS": os.environ.get("DB_CONN_HEALTH_CHECK") == "True",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

CORS_ALLOW_HEADERS = [
    'accept',
    'accept-encoding',
    'authorization',
    'content-type',
    'dnt',
    'origin',
    'user-agent',
    'x-csrftoken',
]

CORS_ALLOW_CREDENTIALS = True

S3_BUCKET_NAME=os.environ.get("S3_BUCKET_NAME")
AWS_ACCESS_KEY_ID=os.environ.get("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY=os.environ.get("AWS_SECRET_ACCESS_KEY")
CLOUDFRONT_CDN=os.environ.get("AWS_CLOUDFRONT_CDN")

# CELERY & REDIS
CELERY_TIMEZONE = "America/New_York"
CELERY_TASK_TRACK_STARTED = True
CELERY_TASK_TIME_LIMIT = 60
REDIS_CONNECTION_HOST=os.environ.get("REDIS_CONNECTION_HOST")
REDIS_CONNECTION_PORT=os.environ.get("REDIS_CONNECTION_PORT")
REDIS_PASSWORD=os.environ.get("REDIS_PASSWORD")
CELERY_BROKER_URL=f"redis://:{REDIS_PASSWORD}@{REDIS_CONNECTION_HOST}:{REDIS_CONNECTION_PORT}/1"
CELERY_RESULTS_BACKEND=f"redis://:{REDIS_PASSWORD}@{REDIS_CONNECTION_HOST}:{REDIS_CONNECTION_PORT}/2"
CELERY_TASK_SEND_SENT_EVENT = True
CELERY_WORKER_SEND_TASK_EVENTS = True

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": f"redis://:{REDIS_PASSWORD}@{REDIS_CONNECTION_HOST}:{REDIS_CONNECTION_PORT}/4",
    }
}

SESSION_SAVE_EVERY_REQUEST = True
SESSION_COOKIE_AGE = 900

# ASGI 
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [
                {
                    "address" : f"redis://:{REDIS_PASSWORD}@{REDIS_CONNECTION_HOST}:{REDIS_CONNECTION_PORT}/3",
                    "socket_timeout": 35,
                    "socket_connect_timeout": 35
                }
            ]
        },
    },
}

ASGI_APPLICATION="api.asgi.application"

LANGUAGE_CODE = 'en-us'
TIME_ZONE = "America/New_York"
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'static'
STATICFILE_DIRS = [
    BASE_DIR / 'static'
]

MEDIA_ROOT = BASE_DIR / 'uploadable_docs'
MEDIA_URL = 'uploadable_docs/'

# Email
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}
