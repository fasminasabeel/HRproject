from django.shortcuts import render,redirect
from .models import Employee
def home(request):
    return render(request, "home.html")

def login_view(request):
    error = ""
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')
        captcha_input = request.POST.get('captcha_input')
        captcha_value = request.POST.get('captcha_value')

        try:
            emp = Employee.objects.get(username=username, password=password, role=role)
            if captcha_input == captcha_value:
                return render(request, "empdashboard.html", {"employee": emp})
            else:
                error = "Captcha is incorrect."
        except Employee.DoesNotExist:
            error = "Invalid Data"

    return render(request, "login.html", {"error": error})

