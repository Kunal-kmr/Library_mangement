from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=250)
    author = models.CharField(max_length=50)
    genre = models.CharField(max_length=100)
    publication_year = models.DateField()
    ISBN = models.CharField(max_length=13)
    copies = models.IntegerField()


    # ISBN format, publication year valid, copies non-negative

    def clean(self):
        if len(self.ISBN) != 10 and len(self.ISBN) != 13:
            raise ValidationError("ISBN must be exactly 10 or 13 characters long")
        
        if len(self.ISBN) == 13 and not self.ISBN.isdigit():
            raise ValidationError("ISBN-13 must contain only numbers")
        
        if len(self.ISBN) == 10 and not self.ISBN.isdigit():
            raise ValidationError("ISBN-10 must contain only numbers")
        
        if self.copies < 0:
            raise ValidationError("Book copies can't be in negative")
        


    