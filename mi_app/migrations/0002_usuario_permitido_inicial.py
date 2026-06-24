from django.db import migrations


EMAIL_PERMITIDO = 'annavillegas@live.com.ar'
CODIGO_VALIDACION = 'PX-2026'


def crear_usuario_permitido(apps, schema_editor):
    UsuarioPermitido = apps.get_model('mi_app', 'UsuarioPermitido')
    UsuarioPermitido.objects.get_or_create(
        email=EMAIL_PERMITIDO,
        defaults={
            'nombre': 'Ana Villegas',
            'codigo_validacion': CODIGO_VALIDACION,
        },
    )


def borrar_usuario_permitido(apps, schema_editor):
    UsuarioPermitido = apps.get_model('mi_app', 'UsuarioPermitido')
    UsuarioPermitido.objects.filter(email=EMAIL_PERMITIDO).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('mi_app', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(crear_usuario_permitido, borrar_usuario_permitido),
    ]
