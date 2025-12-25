from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from .models import CustomUser

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        # Если форма не валидна, она будет передана в шаблон с ошибками
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})

@login_required
def profile(request, username):
    user = CustomUser.objects.get(username=username)
    threads = user.threads.all()
    
    context = {
        'profile_user': user,
        'threads': threads,
    }
    return render(request, 'users/profile.html', context)
