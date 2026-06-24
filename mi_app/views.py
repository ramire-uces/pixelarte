import requests

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import (
    LoginView,
    PasswordResetCompleteView,
    PasswordResetConfirmView,
    PasswordResetDoneView,
    PasswordResetView,
)
from django.core.mail import send_mail
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView
from rest_framework.response import Response

from .forms import (
    ContactoForm,
    ConsultaPanelForm,
    EmailLoginForm,
    RecuperarPasswordForm,
    RegistroClienteForm,
    RestablecerPasswordForm,
    ValidacionCuentaForm,
)
from .models import Consulta, UsuarioPermitido
from .serializers import ConsultaSerializer

User = get_user_model()
COLOR_API_URL = 'https://www.thecolorapi.com/id?hex=A3FF12'


def pagina_inicio(request):
    return render(request, template_name='mi_app/index.html')


def portafolio(request):
    return render(request, template_name='mi_app/portafolio.html')


def servicios(request):
    return render(request, template_name='mi_app/servicios.html')


def nosotros(request):
    return render(request, template_name='mi_app/nosotros.html')


def enviar_mail_consulta(consulta):
    asunto = f'Nueva consulta recibida - {consulta.categoria}'
    cuerpo = (
        'Se recibió una nueva consulta desde el sitio PixelArte.\n\n'
        f'Categoría asignada: {consulta.categoria}\n'
        f'Nombre: {consulta.nombre}\n'
        f'Email: {consulta.email}\n'
        f'Asunto: {consulta.asunto}\n\n'
        f'Mensaje:\n{consulta.mensaje}\n'
    )

    send_mail(
        subject=asunto,
        message=cuerpo,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.CLIENT_EMAIL],
        fail_silently=False,
    )


def contacto(request):
    enviado = False
    categoria = None

    if request.method == 'POST':
        formulario = ContactoForm(request.POST)
        if formulario.is_valid():
            consulta = formulario.save()
            categoria = consulta.categoria
            enviado = True
            formulario = ContactoForm()

            try:
                enviar_mail_consulta(consulta)
                messages.success(request, 'Tu consulta fue registrada correctamente.')
            except Exception:
                messages.warning(request, 'Tu consulta fue registrada, pero no se pudo enviar el correo automático.')
    else:
        formulario = ContactoForm()

    contexto = {
        'formulario': formulario,
        'enviado': enviado,
        'categoria': categoria,
    }

    return render(request, template_name='mi_app/contacto.html', context=contexto)


def obtener_color_destacado():
    try:
        respuesta = requests.get(COLOR_API_URL, timeout=6)
        respuesta.raise_for_status()
        datos = respuesta.json()

        return {
            'nombre': datos.get('name', {}).get('value', 'Verde PixelArte'),
            'hex': datos.get('hex', {}).get('value', '#A3FF12'),
            'rgb': datos.get('rgb', {}).get('value', 'rgb(163, 255, 18)'),
            'contraste': datos.get('contrast', {}).get('value', '#000000'),
            'api_url': COLOR_API_URL,
        }
    except requests.RequestException:
        return {
            'nombre': 'Verde PixelArte',
            'hex': '#A3FF12',
            'rgb': 'rgb(163, 255, 18)',
            'contraste': '#000000',
            'api_url': COLOR_API_URL,
            'error': 'No se pudo consultar la API externa en este momento.',
        }


def inspiracion(request):
    color = obtener_color_destacado()
    return render(request, template_name='mi_app/inspiracion.html', context={'color': color})


def registro(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        formulario = RegistroClienteForm(request.POST)

        if formulario.is_valid():
            email = formulario.cleaned_data['email']
            usuario_permitido = UsuarioPermitido.objects.filter(email__iexact=email).first()

            if not usuario_permitido:
                messages.error(request, 'Acceso restringido. No está autorizado a utilizar este sistema.')
                return render(request, 'mi_app/registro.html', {'formulario': formulario})

            usuario = User.objects.create_user(
                username=email,
                email=email,
                password=formulario.cleaned_data['password1'],
                first_name=formulario.cleaned_data['nombre'],
                last_name=formulario.cleaned_data['apellido'],
                is_active=False,
            )

            enlace_validacion = request.build_absolute_uri(reverse('validar_cuenta')) + f'?email={email}'
            cuerpo = (
                'Para validar su cuenta de PixelArte, ingrese al enlace indicado y cargue el código.\n\n'
                f'Código de validación: {usuario_permitido.codigo_validacion}\n'
                f'Enlace de validación: {enlace_validacion}\n'
            )

            send_mail(
                subject='Validación de cuenta - PixelArte',
                message=cuerpo,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )

            messages.success(request, 'Le llegará un correo para validar su cuenta')
            return redirect('validar_cuenta')
    else:
        formulario = RegistroClienteForm()

    return render(request, 'mi_app/registro.html', {'formulario': formulario})


def validar_cuenta(request):
    email_inicial = request.GET.get('email', '')

    if request.method == 'POST':
        formulario = ValidacionCuentaForm(request.POST)

        if formulario.is_valid():
            email = formulario.cleaned_data['email'].lower().strip()
            codigo = formulario.cleaned_data['codigo_validacion'].strip()

            usuario_permitido = UsuarioPermitido.objects.filter(
                email__iexact=email,
                codigo_validacion=codigo,
            ).first()

            if not usuario_permitido:
                messages.error(request, 'El código de validación no es correcto.')
                return render(request, 'mi_app/validar_cuenta.html', {'formulario': formulario})

            usuario = User.objects.filter(username=email).first()

            if not usuario:
                messages.error(request, 'No existe una cuenta pendiente para este correo.')
                return render(request, 'mi_app/validar_cuenta.html', {'formulario': formulario})

            usuario.is_active = True
            usuario.save(update_fields=['is_active'])
            login(request, usuario)

            messages.success(request, 'Cuenta validada correctamente.')
            return redirect('dashboard')
    else:
        formulario = ValidacionCuentaForm(initial={'email': email_inicial})

    return render(request, 'mi_app/validar_cuenta.html', {'formulario': formulario})


class IniciarSesionView(LoginView):
    template_name = 'mi_app/login.html'
    authentication_form = EmailLoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('dashboard')


@require_POST
def cerrar_sesion(request):
    logout(request)
    messages.success(request, 'Sesión cerrada correctamente.')
    return redirect('inicio')


@login_required
def dashboard(request):
    consultas = Consulta.objects.all()
    contexto = {
        'total_solicitudes': consultas.count(),
        'ultimas_consultas': consultas[:5],
    }
    return render(request, 'mi_app/dashboard.html', contexto)


@login_required
def panel_consultas(request):
    consultas = Consulta.objects.all()
    total_solicitudes = consultas.count()
    conteo = consultas.values('categoria').annotate(total=Count('id'))

    conteo_por_categoria = {
        Consulta.CATEGORIA_COMERCIAL: 0,
        Consulta.CATEGORIA_TECNICA: 0,
        Consulta.CATEGORIA_RRHH: 0,
        Consulta.CATEGORIA_GENERAL: 0,
    }

    for item in conteo:
        conteo_por_categoria[item['categoria']] = item['total']

    contexto = {
        'consultas': consultas,
        'total_solicitudes': total_solicitudes,
        'conteo_por_categoria': conteo_por_categoria,
    }

    return render(request, 'mi_app/panel_consultas.html', contexto)


@login_required
def editar_consulta(request, consulta_id):
    consulta = get_object_or_404(Consulta, id=consulta_id)

    if request.method == 'POST':
        formulario = ConsultaPanelForm(request.POST, instance=consulta)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'La solicitud fue modificada correctamente.')
            return redirect('panel_consultas')
    else:
        formulario = ConsultaPanelForm(instance=consulta)

    return render(request, 'mi_app/editar_consulta.html', {'formulario': formulario, 'consulta': consulta})


@login_required
def eliminar_consulta(request, consulta_id):
    consulta = get_object_or_404(Consulta, id=consulta_id)

    if request.method == 'POST':
        consulta.delete()
        messages.success(request, 'La solicitud fue eliminada correctamente.')
        return redirect('panel_consultas')

    return render(request, 'mi_app/eliminar_consulta.html', {'consulta': consulta})


class ConsultaListAPIView(ListAPIView):
    queryset = Consulta.objects.all()
    serializer_class = ConsultaSerializer


@api_view(['GET'])
def color_destacado_api(request):
    return Response({
        'api_externa': COLOR_API_URL,
        'color_destacado': obtener_color_destacado(),
    })


class RecuperarPasswordView(PasswordResetView):
    template_name = 'registration/password_reset_form.html'
    email_template_name = 'registration/password_reset_email.html'
    subject_template_name = 'registration/password_reset_subject.txt'
    form_class = RecuperarPasswordForm
    success_url = reverse_lazy('password_reset_done')


class RecuperarPasswordEnviadoView(PasswordResetDoneView):
    template_name = 'registration/password_reset_done.html'


class RestablecerPasswordView(PasswordResetConfirmView):
    template_name = 'registration/password_reset_confirm.html'
    form_class = RestablecerPasswordForm
    success_url = reverse_lazy('password_reset_complete')


class RestablecerPasswordCompletoView(PasswordResetCompleteView):
    template_name = 'registration/password_reset_complete.html'
