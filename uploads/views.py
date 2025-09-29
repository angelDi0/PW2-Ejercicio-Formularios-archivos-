from django.views import View
from django.shortcuts import render, redirect
from .forms import DocumentoForm
from .models import Documento
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import ListView
from django.http import JsonResponse

class DocumentoUploadView(View):
    def get(self, request):
        form = DocumentoForm()
        return render(request, "uploads/upload.html", {"form": form})

    def post(self, request):
        form = DocumentoForm(request.POST, request.FILES)
        if form.is_valid():
            archivo = form.cleaned_data['archivos']
            descripcion = form.cleaned_data.get('descripcion', '')
            Documento.objects.create(archivo=archivo, descripcion=descripcion)
            return redirect("lista_archivos")
        return render(request, "uploads/upload.html", {"form": form})

@csrf_exempt
def like_documento(request, pk):
    if request.method == "POST":
        doc = Documento.objects.get(pk=pk)
        doc.likes += 1
        doc.save()
        return JsonResponse({"likes": doc.likes})
    return JsonResponse({"error": "Método no permitido"}, status=405)
    
class DocumentoListView(ListView):
    model = Documento
    template_name = "uploads/lista.html"  # crea este template
    context_object_name = "documentos"