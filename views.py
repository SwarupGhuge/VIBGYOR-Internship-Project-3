from django.shortcuts import render,redirect
from . models import Employee
from .forms import Employeeform

# Create your views here.
def Function(request):
    if request.method == 'POST':
        data = Employeeform(request.POST)
        
        if data.is_valid():
            data.save()
            return redirect('functionshow')
    else:
        data = Employeeform()
    return render(request,'Adding_Employee.html',{'form':data})

def Functionshow(request):
    data = Employee.objects.all()
    return render(request,'Dashboard_for_User_Creation.html',{'range':data})

def Functionedit(request,SrNo):
    data = Employee.objects.get(SrNo=SrNo)
    return render(request,'Edit_Update.html',{'range':data})

def Functionupdate(request,SrNo):
    obj = Employee.objects.get(SrNo=SrNo)
    data = Employeeform(request.POST,instance=obj)

    if data.is_valid():
        data.save()
        return redirect('functionshow')
    
def Functiondelete(request,SrNo):
    data = Employee.objects.get(SrNo=SrNo)
    data.delete()
    return redirect('functionshow')


