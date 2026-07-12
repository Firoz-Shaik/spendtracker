from django.http import JsonResponse
from django.views import View
from ..forms import UserLoginForm
from ..services.auth_service import AuthService
from django.shortcuts import render

class LoginView(View):
    def get(self, request):
        form = UserLoginForm()
        return render(request, 'login.html', {'form': form})
    def post(self, request):
        form = UserLoginForm(request.POST)
        if not form.is_valid():
            return JsonResponse({'error': form.errors}, status=400)
        
        clean_data = form.cleaned_data

        auth_service = AuthService()
        user = auth_service.authenticate_user(identifier=clean_data['identifier'], password=clean_data['password'])

        if user:
            return JsonResponse({'message': 'Login successful', 'user_id': user.id}, status=200)
        return JsonResponse({'error': 'Invalid credentials'}, status=401)
    