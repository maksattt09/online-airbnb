from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    RoleChoices = (
        ('guest', 'guest'),
        ('host', 'host'),
        ('admin', 'admin')
    )
    role = models.CharField(max_length=20, choices=RoleChoices, default='guest')
    phone_number = PhoneNumberField(null=True, blank=True)
    avatar = models.ImageField(upload_to='avatar', null=True, blank=True)


class City(models.Model):
    city_name = models.CharField(max_length=100)

    def __str__(self):
        return self.city_name


class Rules(models.Model):

    rules = models.CharField(max_length=64)

    def __str__(self):
        return self.rules


class Guest(models.Model):
    guest_name = models.CharField(max_length=50)  # Исправлено: max_length вместо max_lenght
    guest_image = models.ImageField(upload_to='rules_image', null=True, blank=True)

    def __str__(self):
        return self.guest_name  # Убраны фигурные скобки


class Property(models.Model):
    title = models.CharField(max_length=40)
    description = models.TextField(null=True, blank=True)
    price_per_night = models.PositiveSmallIntegerField()
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    PropertyTypeChoices = (
        ('apartment', 'apartment'),
        ('house', 'house'),
        ('studio', 'studio')
    )
    property_type = models.CharField(max_length=20, choices=PropertyTypeChoices)
    rules = models.ManyToManyField(Rules)
    max_guests = models.PositiveSmallIntegerField()
    max_bedrooms = models.PositiveSmallIntegerField()
    max_bathrooms = models.PositiveSmallIntegerField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="properties")
    is_active = models.BooleanField()

    def __str__(self):
        return f'{self.title}, {self.description}, {self.address}'


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    image = models.ImageField(null=True, blank=True)


class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    quest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    StatusTypeChoices = (
        ('pending', 'pending'),
        ('approved', 'approved'),
        ('rejected', 'rejected'),
        ('cancelled', 'cancelled')
    )
    status = models.CharField(max_length=30, choices=StatusTypeChoices)

    def __str__(self):
        return f'{self.status}'


class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    comment = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.comment


class Amenity(models.Model):
    name = models.CharField(max_length=40)
    icon = models.ImageField(upload_to='icon_image')
    property = models.ManyToManyField(Property)

    def __str__(self):
        return self.name

