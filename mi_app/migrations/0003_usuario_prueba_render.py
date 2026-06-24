from django.db import migrations


def agregar_usuario_prueba(apps, schema_editor):
    UsuarioPermitido = apps.get_model('mi_app', 'UsuarioPermitido')
    UsuarioPermitido.objects.get_or_create(
        email='nicolasr.renterias@gmail.com',
        defaults={
            'nombre': 'Nicolás Renterías',
            'codigo_validacion': 'TEST123',
        },
    )


def borrar_usuario_prueba(apps, schema_editor):
    UsuarioPermitido = apps.get_model('mi_app', 'UsuarioPermitido')
    UsuarioPermitido.objects.filter(email='nicolasr.renterias@gmail.com').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('mi_app', '0002_usuario_permitido_inicial'),
    ]

    operations = [
        migrations.RunPython(agregar_usuario_prueba, borrar_usuario_prueba),
    ]
