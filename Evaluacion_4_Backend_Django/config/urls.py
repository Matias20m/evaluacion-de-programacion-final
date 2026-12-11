from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="API Gestión Comercial - Evaluación N.° 4",
        default_version='v1',
        description=(
            "Documentación automática de la API RESTful (Categorías, Productos, Clientes y Pedidos) "
            "protegida mediante sesiones de Django, grupos y permisos."
        ),
        contact=openapi.Contact(email="soporte@backend-eval4.cl"),
        license=openapi.License(name="Uso Académico INACAP"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Panel Administrativo Django
    path('admin/', admin.site.urls),

    # Autenticación por Sesiones (Login / Logout)
    path(
        'accounts/login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html',
            redirect_authenticated_user=True,
        ),
        name='login',
    ),
    path(
        'accounts/logout/',
        auth_views.LogoutView.as_view(),
        name='logout',
    ),

    # Documentación Automática API (Swagger UI y ReDoc mediante drf-yasg)
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('swagger.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),

    # Endpoints API REST
    path('api/', include('api.urls')),

    # Vistas Web CRUD protegidas
    path('', include('api.web_urls')),
]
