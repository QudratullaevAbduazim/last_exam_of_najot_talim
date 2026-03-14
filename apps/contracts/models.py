from django.db import models
from django.utils import timezone
from apps.users.models import User
from apps.projects.models import Project


class Contract(models.Model):
    STATUS_CHOICES = [
        ('active', 'Faol'),
        ('delivered', 'Topshirildi'),
        ('finished', 'Tugallangan'),
        ('cancelled', 'Bekor qilingan'),
    ]

    project = models.OneToOneField(Project, on_delete=models.CASCADE, related_name='contract')
    client  = models.ForeignKey(User, on_delete=models.CASCADE, related_name='client_contracts')
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='freelancer_contracts')
    agreed_price = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    delivery_note = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Shartnoma'
        verbose_name_plural = 'Shartnomalar'
        db_table = 'contracts'
        ordering = ['-created_at']

    def __str__(self):
        return f"Contract: {self.project.title}"
