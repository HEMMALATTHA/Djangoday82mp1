from django.shortcuts import render,redirect

# Create your views here.
from .forms import StudentForm
from .models import Student

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('view_cards')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})

def view_cards(request):
    students = Student.objects.all()
    return render(request, 'view_cards.html', {'students': students})