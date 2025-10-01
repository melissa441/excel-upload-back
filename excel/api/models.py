# models.py
from django.db import models
from django.contrib.auth.models import User

class ExcelFile(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="excels")
    file = models.FileField(upload_to="excels/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    data = models.JSONField(null=True, blank=True)  # list of dicts for rows

    def __str__(self):
        return f"{self.file.name} - {self.owner.username}"
