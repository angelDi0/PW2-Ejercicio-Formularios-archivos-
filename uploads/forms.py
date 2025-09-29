from django import forms
from .widgets import MultiFileInput  # O usa FileInput si prefieres

class DocumentoForm(forms.Form):
    archivos = forms.FileField(
        widget=forms.FileInput(),  # No uses attrs={"multiple": True}
        label="Selecciona una imagen o PDF"
    )
    descripcion = forms.CharField(max_length=255, required=False, label="Descripción")

    def clean(self):
        cleaned_data = super().clean()
        archivo = self.files.get("archivos")
        if not archivo:
            raise forms.ValidationError("No se envió ningún archivo. Verifica el tipo de codificación del formulario.")
        tipos_permitidos = [
            "application/pdf", "application/x-pdf",
            "image/jpeg", "image/png"
        ]
        extensiones_permitidas = [".pdf", ".jpg", ".jpeg", ".png"]
        if archivo.content_type not in tipos_permitidos or not any(archivo.name.lower().endswith(ext) for ext in extensiones_permitidas):
            raise forms.ValidationError(
                f"{archivo.name} no es válido. Solo se permiten imágenes (jpg, png) o PDF."
            )
        cleaned_data['archivos'] = archivo
        return cleaned_data