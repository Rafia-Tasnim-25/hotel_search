from django.db import models


class GFG(models.Model):
    DESTINATION_CHOICES = [
        ('Dhaka', 'Dhaka'),
        ('Sreemangal', 'Sreemangal'),
        ('Sajek Valley', 'Sajek Valley'),
        ("Cox's Bazar", "Cox's Bazar"),
        ("Saint Martin's Island", "Saint Martin's Island"),
    ]

    hotel_name = models.CharField(max_length=255)
    location = models.CharField(
        max_length=255,
        choices=DESTINATION_CHOICES,
        default='Dhaka',
    )
    hotel_price = models.IntegerField()
    hotel_description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.hotel_name} ({self.location})"