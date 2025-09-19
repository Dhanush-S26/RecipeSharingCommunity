from django.shortcuts import render

# Create your views here.
# def signup(request):
#     if request.method == "POST":
#         username = request.POST['username']
#         password = request.POST['password']
#         phoneno = request.POST['phoneno']
#     return render(request,'signup.html')
# def login(request):
#     return request(request,'login.html')
def landing(request):
    return render(request,'landing.html')
def biriyani(request):
    return render(request,'biriyani.html')
def chat(request):
    return render(request,'chat.html')
def curry(request):
    return render(request,'curry.html')
def friedrice(request):
    return render(request,'friedrice.html')
def grill(request):
    return render(request,'grill.html')
def idlidosa(request):
    return render(request,'idlidosa.html')
def noodles(request):
    return render(request,'noodles.html')
def parotta(request):
    return render(request,'parotta.html')
def variety(request):
    return render(request,'variety.html')