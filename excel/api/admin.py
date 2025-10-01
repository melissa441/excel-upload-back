# admin.py
from django.contrib import admin
from .models import ExcelFile

@admin.register(ExcelFile)
class ExcelFileAdmin(admin.ModelAdmin):
    list_display = ("id", "owner", "file", "uploaded_at")
    list_filter = ("uploaded_at", "owner")
    search_fields = ("owner__username", "file")
