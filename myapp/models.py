from django.db import models

class RentCalculation(models.Model):
    monthly_rent = models.FloatField()
    people = models.IntegerField()
    food_expense = models.FloatField()
    electricity_units = models.FloatField()
    charge_per_unit = models.FloatField()

    electricity_bill = models.FloatField()
    total_expense = models.FloatField()
    per_person_share = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Rent Split - {self.created_at.strftime('%d-%m-%Y')}"