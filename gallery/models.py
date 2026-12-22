from django.db import models

class Painting(models.Model):
    name = models.CharField(max_length=100)
    medium = models.CharField(max_length=100)
    size = models.CharField(max_length=50)
    tools_used = models.CharField(max_length=200)
    image = models.ImageField(upload_to='paintings/', blank=True, null=True)
    def __str__(self):
        return self.name
    