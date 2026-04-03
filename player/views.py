from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import PlayerSave
from .serializers import PlayerSaveSerializer
from django.shortcuts import get_object_or_404


class PlayerSaveView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            save = PlayerSave.objects.get(user=request.user)
            return Response({"save": PlayerSaveSerializer(save).data})
        except PlayerSave.DoesNotExist:
            return Response({"message": "No save found"}, status=404)

    def post(self, request):
        data = request.data

        update_data = {
            "world_seed": data.get("world_seed"),
            "current_day": data.get("current_day", 1),
            "player_pos": data.get("player", {}).get("position", {"x": 0, "y": 0}),
            "player_health": data.get("player", {}).get("health", 100),
            "inventory": data.get("player", {}).get("inventory", {}),
            "structures": data.get("world", {}).get("placed_structures", []),
            "farm_plots": data.get("world", {}).get("farm_plots", []),
        }

        save, created = PlayerSave.objects.update_or_create(
            user=request.user,
            defaults=update_data
        )

        return Response({
            "message": "Save successful",
            "save": PlayerSaveSerializer(save).data
        })

    def delete(self, request):
        PlayerSave.objects.filter(user=request.user).delete()
        return Response({"message": "Save deleted"})