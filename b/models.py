from django.db import models

class Blogs(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    time = models.DateTimeField()

    def __str__(self):
        return self.title


class Contact(models.Model):
    path = models.CharField(max_length=100)
    link = models.TextField()

