from django.shortcuts import render, redirect
from students.models import Student

# Create your views here.
def homepage(request):
    all_students =  Student.objects.all()
    total_students = Student.objects.all().count

    context = {
        "all_student" : all_students,
        "total_student" : total_students
    }
    return render(request, 'index.html', context)

def attendence(request):
    return render(request, 'home.html')

def newstudent(request):
    if request.method =='POST':
        form_data = request.POST
        s_fname = form_data.get('fname')
        s_lname = form_data.get('lname')
        s_email = form_data.get('email')
        s_number = form_data.get('number')
        s_gender = form_data.get('gender')
        s_dob = form_data.get('dob')

        new_student = Student()
        new_student.fname = s_fname
        new_student.lname = s_lname
        new_student.email = s_email
        new_student.phone = s_number
        new_student.gender = s_gender
        new_student.dob = s_dob
        new_student.save()

        return redirect('/')
    return render(request, 'add.html')
