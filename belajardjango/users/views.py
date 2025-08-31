from django.shortcuts import render, redirect 
from django.contrib.auth.forms import UserCreationForm ,AuthenticationForm
from django.contrib.auth import login, logout

def registers_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(form.save())  # simpan user baru
            return redirect("posts:list")  # arahkan ke posts:list setelah register
    else:
        form = UserCreationForm()  # kalau GET, buat form kosong

    return render(request, 'users/registers.html', {"form": form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            if 'next' in request.POST:
                return redirect(request.POST.get('next'))
            else:
                return redirect("posts:list")
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {"form": form})
        
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("posts:list")
        
