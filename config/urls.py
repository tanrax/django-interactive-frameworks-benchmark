from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from liveview.realtime import liveview_path

urlpatterns = [
	liveview_path(),
	path('admin/', admin.site.urls),
	path('unicorn/', include('django_unicorn.urls')),
	path('', include('alerts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
