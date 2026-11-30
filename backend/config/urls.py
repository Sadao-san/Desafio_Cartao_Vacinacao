from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter

from usuario.views import UsuarioViewSet
from vacina.views import VacinaViewSet
from vacinacao.views import VacinacaoViewSet

router = DefaultRouter()
router.register(r'vacinas', VacinaViewSet, basename='vacina')
router.register(r'usuarios', UsuarioViewSet, basename='usuario')
router.register(r'vacinacoes', VacinacaoViewSet, basename='vacinacao')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
