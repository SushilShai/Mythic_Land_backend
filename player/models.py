from django.db import models
from django.conf import settings

class PlayerSave(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    world_seed = models.IntegerField()
    current_day = models.IntegerField(default=1)

    player_pos = models.JSONField(default=dict)
    player_health = models.IntegerField(default=100)

    inventory = models.JSONField(default=dict)

    structures = models.JSONField(default=list)
    farm_plots = models.JSONField(default=list)

    saved_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Save for {self.user}"