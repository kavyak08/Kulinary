from django.urls import path
from user_app import views

urlpatterns = [
    path('signup/', views.signup, name="signup"),
    path('login/', views.login, name="login"),
    path('save_user/', views.save_user, name="save_user"),

]