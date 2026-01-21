from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'

        labels = {

            'author' : 'Author Name',
            'genre' : 'Genre Type',
            'publication_year' : 'Publication Year',
            'ISBN' : 'ISBN',
            'copies' : 'Book Copies'
        }

        widgets = {
            'publication_year': forms.DateInput(attrs={'type': 'date'})
        }
