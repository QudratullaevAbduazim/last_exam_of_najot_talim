from django.db import models
from django.utils import timezone
from apps.users.models import User


class Project(models.Model):
    STATUS_CHOICES = [
        ('open',        'Ochiq'),
        ('in_progress', 'Jarayonda'),
        ('completed',   'Tugallangan'),
        ('cancelled',   'Bekor qilingan'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    budget = models.DecimalField(max_digits=12, decimal_places=2)
    deadline = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Loyiha'
        verbose_name_plural = 'Loyihalar'
        db_table = 'projects'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_bid_count(self):
        return self.bids.count()

    @property
    def status_badge(self):
        return {'open': 'badge-success', 'in_progress': 'badge-warning',
                'completed': 'badge-info', 'cancelled': 'badge-danger'}.get(self.status, 'badge-secondary')
