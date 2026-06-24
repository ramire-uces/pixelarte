from django.urls import path

from . import views

urlpatterns = [
    path('', views.pagina_inicio, name='inicio'),
    path('portafolio/', views.portafolio, name='portafolio'),
    path('servicios/', views.servicios, name='servicios'),
    path('nosotros/', views.nosotros, name='nosotros'),
    path('inspiracion/', views.inspiracion, name='inspiracion'),
    path('contacto/', views.contacto, name='contacto'),

    path('registro/', views.registro, name='registro'),
    path('validar-cuenta/', views.validar_cuenta, name='validar_cuenta'),
    path('login/', views.IniciarSesionView.as_view(), name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('recuperar-password/', views.RecuperarPasswordView.as_view(), name='password_reset'),
    path('recuperar-password/enviado/', views.RecuperarPasswordEnviadoView.as_view(), name='password_reset_done'),
    path('restablecer-password/<uidb64>/<token>/', views.RestablecerPasswordView.as_view(), name='password_reset_confirm'),
    path('restablecer-password/completo/', views.RestablecerPasswordCompletoView.as_view(), name='password_reset_complete'),

    path('panel/consultas/', views.panel_consultas, name='panel_consultas'),
    path('panel/consultas/<int:consulta_id>/editar/', views.editar_consulta, name='editar_consulta'),
    path('panel/consultas/<int:consulta_id>/eliminar/', views.eliminar_consulta, name='eliminar_consulta'),

    path('api/consultas/', views.ConsultaListAPIView.as_view(), name='api_consultas'),
    path('api/color-destacado/', views.color_destacado_api, name='api_color_destacado'),
]
