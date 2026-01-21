from django.urls import path
from .views import book_form,show_record,view,update,delete,home,about,contact

urlpatterns = [
    
    path('home/',home,name = 'home_url'),
    path('book_form/',book_form,name = 'book_form_url'),
    path('show/',show_record,name = 'show_record_url'),
    path('view/<int:pk>/',view,name = 'view_url'),
    path('update/<int:pk>/',update,name = 'update_url'),
    path('delete/<int:pk>/',delete,name = 'delete_url'),
    path('about/', about, name='about_url'),
    path('contact/', contact, name='contact_url'),

]