from django.shortcuts import render,redirect
from django.core.mail import send_mail
from .models import employees,emplyperformance,companypic
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout


def home(request):
    if request.user.is_authenticated:
        a = employees.objects.filter(username=request.user.username).first()
        b=int(a.presentdays/a.totaldays*100)
        c=emplyperformance.objects.filter(name=request.user.username).first()
        return render(request, 'home.html', {'a': a,'b':b,'c':c})
    else:
        return render(request, 'home.html', {'a': None})
   

def admins(request):
    if request.method=='POST':
        username=request.POST.get('name')
        password=request.POST.get('password')
        
        if username =='admin' and password =='admin':
            return redirect(emplydata)
        else:
            return render(request,'admin.html',{'msg':'invalid'})
    a=companypic.objects.filter(photoname='icon').first()
    return render(request,'admin.html',{'a':a})

def sign(request):
    if request.method=='POST':
        name=request.POST.get('name')
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        place=request.POST.get('place')
        dept=request.POST.get('dept')
        dop=request.POST.get('dop')
        salary=request.POST.get('salary')
        if User.objects.filter(username=username).exists():
            return render(request,'sign.html',{'name':'username is already exists'})
        if User.objects.filter(email=email).exists():
            return render(request,'sign.html',{'email':'email is already exists'})
        employees.objects.create(name=name,username=username,password=password,email=email,phone=phone,place=place,dept=dept,dop=dop,salary=salary)
        user=User.objects.create_user(username=username,password=password,email=email)
        user.save()
        login(request,user)
        send_mail(
            subject='LIBIN college of engineering',
            message=f'This is your username={username},This is your password={password}',
        
            from_email='vengatlibin@gmail.com',
            recipient_list=[email],
            fail_silently=False,
        )
        return redirect(emplydata)
    return render(request,'sign.html')

def logins(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user and employees.objects.filter(username=username,password=password).exists():
            login(request,user)
            return redirect(home)
        else:
            return render(request,'login.html',{'msg':'invalid Username or Password'})
    a=companypic.objects.filter(photoname='user').first()
    return render(request,'login.html',{'a':a})

def logouts(request):
    logout(request)
    return redirect(logins)

def emplydata(request):
    data=employees.objects.all()
    return render(request,'emplydata.html',{'data':data})
        

def update(request):
    if request.method=='POST':
        id=request.POST.get('id')
        name=request.POST.get('name')
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        place=request.POST.get('place')
        dept=request.POST.get('dept')
        dop=request.POST.get('dop')
        salary=request.POST.get('salary')
        presentdays=request.POST.get('presentdays')
        totaldays=request.POST.get('totaldays')

        employees.objects.filter(id=id).update(name=name,username=username,password=password,email=email,phone=phone,place=place,dept=dept,dop=dop,salary=salary,presentdays=presentdays,totaldays=totaldays)
        return redirect(emplydata)
    return render(request,'update.html')

def update_value(request,id):
    a=employees.objects.filter(id=id).first()
    return render(request,'update.html',{'a':a})

def delete(request):
    if request.method=='POST':
        id=request.POST.get('id')
        name=request.POST.get('name')
        employees.objects.filter(id=id).delete()
        return redirect(emplydata)
    return render(request,'delete.html')
def delete_value(request,id):
    a=employees.objects.filter(id=id).first()
    return render(request,'delete.html',{'a':a})

def select(request):
    a=companypic.objects.all()
    d={'a':a}
    return render(request,'select.html',d)

def search(request):
    id=request.GET["id"]
    data=employees.objects.filter(id=id).values()
    return render(request,'emplydata.html',{'data':data})

def about(request):
    return render(request,'about.html')

def attendence(request):
        if request.method=='GET':
            day=request.GET['day']
            total=request.GET['total']
            c=int(day)/int(total)*100
            a=int(c)
            return render(request,'home.html',{'c':a})
        
def performance(request):
    if request.method=='POST':
        name=request.POST.get('name')
        emplyid=request.POST.get('emplyid')
        task=request.POST.get('task')
        time=request.POST.get('time')
        presntation=request.POST.get('presntation')
        decipline=request.POST.get('decipline')
        total=int(task)+int(time)+int(presntation)+int(decipline)
        pre=total/400*100
        emplyperformance.objects.create(name=name,
        emply_id=emplyid,task=task,time=time,presntation=presntation,decipline=decipline,pre=pre)   
        return redirect(emplydata)
    return render(request,'performance.html')


def performance_value(request,id):
    a=employees.objects.filter(id=id).first()
    return render(request,'performance.html',{'a':a})
        

def overall_performance(request):
    a=emplyperformance.objects.all()
    return render(request,'performancetable.html',{'a':a})


def display(request):
    a=companypic.objects.all()
    return render(request,'display.html',{'a':a})
