import uuid

from django.db import models

class Payment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=10)
    status = models.CharField(max_length=20, default="PENDING")

    def __str__(self):
        return f"{self.amount} {self.currency} - {self.status}"
