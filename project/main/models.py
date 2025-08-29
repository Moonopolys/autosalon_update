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
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name='Moshina brandi')
    name = models.CharField(max_length=255, verbose_name='Moshina nomi')
    year = models.DateTimeField(verbose_name='Moshina ishlab chiqarilgan')
    description = models.TextField(verbose_name='Moshina haqida')
    image = models.ImageField(upload_to="images/", null=True, blank=True, verbose_name='Moshina rasmi')
    price = models.IntegerField(verbose_name='Narxi')
    color = models.ForeignKey(Color, on_delete=models.CASCADE, verbose_name='Rangi')

    def __str__(self):
        return self.name