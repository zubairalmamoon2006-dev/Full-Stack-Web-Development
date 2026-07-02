from django.db import models
from django.contrib.auth.models import User


class Bounty(models.Model):
    STATUS_CHOICES = [
        ('wanted', 'Wanted'),
        ('captured', 'Captured'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bounties')
    target_name = models.CharField(max_length=255)
    reward = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='wanted')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.target_name} - ${self.reward} ({self.status})"
