from django.urls import path
from .views import *
urlpatterns = [
    path("accounts/account/change/password_done/", account_change_password_done_view,name="account_change_password_done")
]
