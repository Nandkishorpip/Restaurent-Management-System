from .views import homeview,AboutView,MenuView,
from django.urls import path

urlpatterns = [
    path('/',homeview,name="homeview"),
    path('AboutView/<id>/',"AboutView",name="AboutView"),
    path('MenuView/<id>/',"MenuView",name="MenuView"),
    path('Book',login_page,name="login_page"),
    path('logout_page',logout_page,name="logout_page"),
    path('register_page',register_page,name="register_page"),
]