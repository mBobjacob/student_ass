from django.shortcuts import render

# Create your views here.
def homepage(request):
    return render(request, 'index.html')

def attendence(request):
    return render(request, 'home.html')

def newstudent(request):
    if request.methode =='POST':
        form_data = request.POST
        s_fname =form_data.get('fname')
        s_lname =form_data.get('lname')
        s_email =form_data.get('email')
        s_number =form_data.get('number')
        s_gender =form_data.get('gender')
        s_dob =form_data.get('dob')
    return render(request, 'add.html')
