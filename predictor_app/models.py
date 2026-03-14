from django.db import models

class Prediction(models.Model):

    age = models.IntegerField()
    gender = models.IntegerField()
    bmi = models.FloatField()
    systolic_bp = models.IntegerField()
    diastolic_bp = models.IntegerField()
    cholesterol = models.IntegerField()
    smoking = models.IntegerField()
    physical_activity = models.IntegerField()

    result = models.CharField(max_length=50)
    probability = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction {self.id} - {self.result}"
