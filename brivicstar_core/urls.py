from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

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
    path('admin/', admin.site.urls),
    path('', api_root, name='api-root'),
    path('api/v1/nextgen/', include('nextgen_b2b.urls')),
]