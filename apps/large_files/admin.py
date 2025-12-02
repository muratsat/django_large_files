from django.contrib import admin

from .models import LargeFile

# Register your models here.

@admin.register(LargeFile)
class LargeFileAdmin(admin.ModelAdmin):
    list_display = ('id', 'file', 'uploaded_at')
