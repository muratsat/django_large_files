from django.db import models

# Create your models here.


class LargeFile(models.Model):
    file = models.FileField(upload_to='large_files/')
    uploaded_at = models.DateTimeField(auto_now_add=True)