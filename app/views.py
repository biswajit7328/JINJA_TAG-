from django.shortcuts import render
# Create your views here.
def condition(request):
    d={'name':'AKASH','age':25}
    return render(request,'condition.html',d)