from django.shortcuts import render,redirect
from .models import *
import bcrypt
# Create your views here.
def register(request):
    if request.method=='POST':
        name= request.POST['name']
        email=request.POST['email']
        password=request.POST['password']
        cnf_password=request.POST['cnf_password']
        
        if password==cnf_password:
            hashed_password=bcrypt.hashpw(password.encode('utf-8'),
            bcrypt.gensalt())
            Users.objects.create(name=name,email=email,password=hashed_password.decode('utf-8'))
            return redirect(login)
    return render(request,'register.html')
    
    
def login(request):
    if request.method=='POST':
        email=request.POST['email']
        password=request.POST['password']
        
        try:
            user=Users.objects.get(email=email)
            print(user)
            
            if bcrypt.checkpw(
              password.encode('utf-8'),
              user.password.encode('utf-8')  
            ):
                request.session['user']=user.id
                return redirect(index)
            else:
                print("password doesnot exisits")
        except:
            print("user doesnot exists")
            return redirect(login)
    return render(request,'login.html')
    
    
def index(request):
    if 'user' in request.session:
        return render(request,'index.html')
    else:
        return redirect(login)

def logout(request):
    request.session.flush()
    return redirect(login)