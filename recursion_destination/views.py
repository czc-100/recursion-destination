from django.shortcuts import render
from django.http import HttpResponse

def handler403(request, exception):
    return render(request, '403.html', status=403)