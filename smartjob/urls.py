from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from jobs import views as job_views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', job_views.home_view, name='home'),
    path('about/', job_views.about_view, name='about'),
    path('profile/', job_views.profile, name='profile'),

    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('jobs.urls')),

    path('jobs/', job_views.job_list, name='job_list'),
    path('jobs/<int:pk>/', job_views.job_detail, name='job_detail'),
    path('jobs/<int:pk>/apply/', job_views.apply_job, name='apply_job'),
    path("jobs/api/", job_views.api_job_list, name="api_job_list"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

