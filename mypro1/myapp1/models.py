from django.db import models

# Create your models here.
class blogs(models.Model):
    title= models.CharField(max_length=200)
    content= models.TextField()
    author= models.CharField(max_length=200)
    date= models.DateTimeField(auto_created=True)


    def _str_(self):
       return f"{self.title} by {self.author} on {self.date.strftime('%Y-%m-%d ')}"


