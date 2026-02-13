from django.shortcuts import render
from django.http import HttpResponse
from .models import Department, Doctors
from .forms import BookingForm
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

@login_required
def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'confirmation.html')

    form = BookingForm()
    dict_form = {
        'formmm': form
    }
    return render(request, 'booking.html', dict_form)

def doctors(request):
    dict_docs = {
        'doctors': Doctors.objects.all()
    }
    return render(request, 'doctors.html', dict_docs)

def department(request):
    dict_dept = {
        'dept': Department.objects.all()
    }
    return render(request, 'department.html', dict_dept)

def contact(request):
    return render(request, 'contact.html')
