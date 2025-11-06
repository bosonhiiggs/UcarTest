from django.db import models

from incident.constants import IncidentStatusConstant, IncidentSourceConstant


class Incident(models.Model):
    message = models.TextField()
    status = models.SmallIntegerField(
        'Статус инцидента',
        default=0,
        choices=IncidentStatusConstant.CHOICES,
        null=False,
    )
    source = models.SmallIntegerField(
        'Источник инцидента',
        default=0,
        choices=IncidentSourceConstant.CHOICES,
        null=False,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'incident'

        verbose_name = "Инцидент"
        verbose_name_plural = "Инциденты"
        ordering = ['-created_at']
