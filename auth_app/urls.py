from django.urls import path
from .views import new_user,log_in,log_out


urlpatterns = [
    path('signup/', new_user, name='sign_url'),
    path('login/', log_in, name='login_url'),
    path('logout/', log_out, name='logout_url'),
]