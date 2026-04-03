from rest_framework import serializers
from .models import PlayerSave

class PlayerSaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlayerSave
        fields = "__all__"
        read_only_fields = ["user", "saved_at"]