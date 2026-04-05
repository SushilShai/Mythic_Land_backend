from django.contrib import admin
from .models import PlayerSave
# Register your models here.
@admin.register(PlayerSave)
class PlayerSaveAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "saved_at")
    search_fields = ("user__username",)
    list_filter = ("saved_at",)