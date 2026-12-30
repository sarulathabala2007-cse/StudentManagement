from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Display all students
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})


# Add student
def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        course = request.POST['course']

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            course=course
        )

        return redirect('home')

    return render(request, 'add.html')


# Edit student
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.course = request.POST['course']

        student.save()

        return redirect('home')

    return render(request, 'edit.html', {'student': student})


# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('home')

    return render(request, 'delete.html', {'student': student})