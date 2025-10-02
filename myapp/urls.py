from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='login/'), name='root'),  
    path('admin/', admin.site.urls),
    path('api/', include('conversations.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
]