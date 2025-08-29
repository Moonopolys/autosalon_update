from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Color(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    year = models.DateTimeField()
    description = models.TextField()
    image = models.ImageField(upload_to="images/", null=True, blank=True)
    price = models.IntegerField()
    color = models.ForeignKey(Color, on_delete=models.CASCADE)

    def __str__(self):
        return self.name