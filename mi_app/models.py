from django.db import models


class UsuarioPermitido(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    codigo_validacion = models.CharField(max_length=20)

    class Meta:
        verbose_name = 'usuario permitido'
        verbose_name_plural = 'usuarios permitidos'

    def __str__(self):
        return f'{self.nombre} - {self.email}'


class Consulta(models.Model):
    CATEGORIA_COMERCIAL = 'Consulta Comercial'
    CATEGORIA_TECNICA = 'Consulta Técnica'
    CATEGORIA_RRHH = 'Consulta de RRHH'
    CATEGORIA_GENERAL = 'Consulta General'

    CATEGORIAS = [
        (CATEGORIA_COMERCIAL, CATEGORIA_COMERCIAL),
        (CATEGORIA_TECNICA, CATEGORIA_TECNICA),
        (CATEGORIA_RRHH, CATEGORIA_RRHH),
        (CATEGORIA_GENERAL, CATEGORIA_GENERAL),
    ]

    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    asunto = models.CharField(max_length=150)
    mensaje = models.TextField()
    categoria = models.CharField(max_length=30, choices=CATEGORIAS, default=CATEGORIA_GENERAL)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = 'consulta'
        verbose_name_plural = 'consultas'

    def __str__(self):
        return f'{self.nombre} - {self.categoria}'

    @staticmethod
    def clasificar_mensaje(mensaje):
        texto = (mensaje or '').lower()

        palabras_comerciales = ['precio', 'costo', 'tarifa', 'compra']
        palabras_tecnicas = ['soporte', 'error', 'problema', 'ayuda']
        palabras_rrhh = ['trabajo', 'cv', 'empleo', 'linkedin']

        if any(palabra in texto for palabra in palabras_comerciales):
            return Consulta.CATEGORIA_COMERCIAL

        if any(palabra in texto for palabra in palabras_tecnicas):
            return Consulta.CATEGORIA_TECNICA

        if any(palabra in texto for palabra in palabras_rrhh):
            return Consulta.CATEGORIA_RRHH

        return Consulta.CATEGORIA_GENERAL

    def save(self, *args, **kwargs):
        self.categoria = self.clasificar_mensaje(self.mensaje)
        super().save(*args, **kwargs)
