from django.urls import path, include
from sesion import views        # Aqui se importan las vistas desde la app creada
from django.contrib.auth import views as auth_views 
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'mascotas', views.MascotaViewSet)
router.register(r'especies', views.EspecieViewSet)

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('inicio/', views.inicio),
    path('nosotros/', views.nosotros, name='sobre-nosotros'),
    path('mascotas/', views.mascotas, name='mascotas'),
    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='sesion/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('favorito/<int:id>/', views.alternar_favorito, name='alternar_favorito'),
    path('favoritos/', views.favoritos, name='favoritos'),
    path('detalle/<int:id>/', views.detalle, name='detalle'),
    path('api/', include(router.urls)),
]

