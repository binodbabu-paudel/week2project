from django.shortcuts import render, get_object_or_404
from .models import Student

# Create your views here.
def home(request):
    context = {
        "title": "Home Page",
        "content": "Welcome to the home page!",
        "features": ['Template Inheritance', 'Static Files', 'Media Files','Dynamic Content','Custom 404 Page'],
        "year": 2026,
    }
    return render(request, 'main/home.html', context)

def about(request):
    context = {
        "title": "About Page",
        "content": "This is the about page.",
    }
    return render(request, 'main/about.html', context)
def contact(request):
    context = {
        "title": "Contact Page",
        "content": "This is the contact page.",
    }
    return render(request, 'main/contact.html', context)

def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students,
        "title": "Student List",
        'today': '2026-01-01',
    }
    return render(request, 'main/student_list.html', context)

def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    context = {
        'student': student,
        "title": f"Student Detail - {student.name}",
    }
    return render(request, 'main/student_detail.html', context)


