from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    notes = models.TextField(blank=True, null=True)
    date = models.DateField(auto_now_add=True)  # ✅ Automatically adds creation date

    def __str__(self):
        return f"{self.description} - ₹{self.amount}"
