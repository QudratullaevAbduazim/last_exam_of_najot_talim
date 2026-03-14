from django.db import models
from django.utils import timezone
from apps.users.models import User
from apps.projects.models import Project


class Bid(models.Model):
    STATUS_CHOICES = [
        ('pending',  'Kutilmoqda'),
        ('accepted', 'Qabul qilindi'),
        ('rejected', 'Rad etildi'),
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='bids')
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bids')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name        = 'Taklif'
        verbose_name_plural = 'Takliflar'
        db_table            = 'bids'
        unique_together     = ['project', 'freelancer']
        ordering            = ['-created_at']

    def __str__(self):
        return f"{self.freelancer.username} -> {self.project.title}"

    @property
    def status_badge(self):
        return {'pending': 'badge-warning', 'accepted': 'badge-success',
                'rejected': 'badge-danger'}.get(self.status, 'badge-secondary')
