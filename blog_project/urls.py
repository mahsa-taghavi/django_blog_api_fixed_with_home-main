from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Welcome to the Blog API",
        "available_endpoints": [
            "/api/auth/register/",
            "/api/auth/login/",
            "/api/posts/",
            "/api/categories/",
            "/api/tags/"
        ]
    })

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/', include('blog.urls')),
]
