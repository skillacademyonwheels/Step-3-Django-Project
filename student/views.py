from django.http import HttpResponse
from django.shortcuts import render



def student_dashboard(request):
    return render(request, 'student/dashboard.html')