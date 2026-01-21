from django.db import models

# Create your models here.

class Driver(models.Model):
    driver_name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.TextField()
    mobile_number = models.CharField(max_length=15)
    driver_image = models.ImageField(upload_to='driver_images/')

    # vehicle details

    vehicle_number = models.CharField(max_length=20)

    # family contact details

    family_contact_name = models.CharField(max_length=100)
    family_contact_number = models.CharField(max_length=15)
    family_contact_address = models.TextField()

    is_delete = models.BooleanField(default=False)

    def __str__(self):
        return self.driver_name