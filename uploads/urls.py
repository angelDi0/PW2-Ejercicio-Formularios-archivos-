from django.urls import path
from .views import DocumentoUploadView, DocumentoListView, like_documento

urlpatterns = [
    path("subir/", DocumentoUploadView.as_view(), name="subir_archivo"),
    path("lista/", DocumentoListView.as_view(), name="lista_archivos"),
    path("like/<int:pk>/", like_documento, name="like_documento"),
]
