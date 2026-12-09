from django.contrib import admin
from django.urls import include, path
from chamados import views as chamados_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("contas/", include("django.contrib.auth.urls")),
    path("", include("chamados.urls")),
    path('contas/cadastro/', chamados_views.cadastro, name='cadastro'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
