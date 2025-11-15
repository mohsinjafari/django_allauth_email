from django.shortcuts import render

# Create your views here.

def account_change_password_done_view(request):
    return render(request, "account/password_change_done.html")