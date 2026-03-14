from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from apps.contracts.models import Contract


class Review(models.Model):
    contract = models.OneToOneField(Contract, on_delete=models.CASCADE, related_name='review')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name  = 'Baho'
        verbose_name_plural = 'Baholar'
        db_table = 'reviews'

    def __str__(self):
        return f"{self.contract.project.title} — {self.rating}⭐"

    @property
    def stars(self):
        return '⭐' * self.rating
