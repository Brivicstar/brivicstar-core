from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

# Simple API root view for the base URL
def api_root(request):
    return JsonResponse({
        "corporate_parent": "Brivic Star Enterprises",
        "status": "Online and Operational",
        "ecosystem_arms": {
            "b2b_consulting": "NextGen Edu Services Engine Active",
            "online_institute": "TEM Academy Routing Active",
            "vocational_laboratory": "SkillSnack Engine Active"
        },
        "version": "6.0"
    })

urlpatterns = [
    # Master Admin Portal Panel
    path('admin/', admin.site.urls),
    
    # Base URL Landing View API
    path('', api_root, name='api-root'),
    
    # Decoupled App Endpoints for future frontend connection
    # path('api/v1/accounts/', include('accounts.urls')),
    # path('api/v1/nextgen/', include('nextgen_b2b.urls')),
    # path('api/v1/tem-academy/', include('tem_academy.urls')),
    # path('api/v1/skillsnack/', include('skillsnack.urls')),
]