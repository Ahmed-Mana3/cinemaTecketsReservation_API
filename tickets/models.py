from django.db import models
from django.contrib.auth.models import User
# getting the AUTH_USER_MODEL from settings --> this model will be the sender of the segnal
from django.conf import settings
# whenever the .save() function work on the sender model --> we will send a trigger called "post_save"
from django.db.models.signals import post_save
# import the model that we will work on when we get the trigger
from rest_framework.authtoken.models import Token
# import The reciever decorator that will get the trigger from the sender and get the function to work
from django.dispatch import receiver


class Movie(models.Model):
    name = models.CharField(max_length=100)
    hall = models.CharField(max_length=10)
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return self.name


class Guest(models.Model):
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    content = models.TextField() 


class Reservation(models.Model):
    guest = models.ForeignKey(Guest, related_name='reservation', on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, related_name='reservation', on_delete=models.CASCADE)

    def __str__(self):
        return self.movie.name

# @receiver(trigger, sender of the trigger)
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
# def fun_name(sender of the trigger as "sender", instance that the receiver got, created to check if new user (True) or updated one (Flase), **kwargs get any other parameters the reciever will pass  )
def createNewToken(sender, instance, created, **kwargs):
    if created:
        # if the user is new --> created = True --> so create new Token
        Token.objects.create(user=instance)

