from django.apps import AppConfig


class LargeFilesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.large_files'
