from django.db import models

class Documento(models.Model):
    archivo = models.FileField(upload_to="documentos/")
    fecha_subida = models.DateTimeField(auto_now_add=True)
    descripcion = models.CharField(max_length=255, blank=True)
    likes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.archivo.name
