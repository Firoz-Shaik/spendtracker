from django.shortcuts import render
from ..models import User
from ..forms import CustomUserCreationForm, CustomUserChangeForm
from django.views import View

class RegisterView(View):
    def get(self, request):
        form = CustomUserCreationForm()
        return render(request, 'register.html', {'form': form})
    def post(self, request):
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            user = form.cleaned_data.get('username')
            message = f'Account created for {user}.'
            return render(request, 'login.html', {'message': message})
        return render(request, 'register.html', {'form': form})