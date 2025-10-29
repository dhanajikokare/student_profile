from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        course = request.POST['course']
        age = request.POST['age']
        Student.objects.create(name=name, email=email, course=course, age=age)
        return redirect('student_list')
    return render(request, 'students/add_student.html')
