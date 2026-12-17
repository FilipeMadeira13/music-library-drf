from django.contrib import admin
from django.forms import ModelForm
from django.http import HttpRequest

from biblioteca.avaliacao import calcular_avaliado_em
from biblioteca.models import Album, Artista


@admin.register(Artista)
class ArtistaAdmin(admin.ModelAdmin):
    list_display = ["nome"]
    search_fields = ["nome"]


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = [
        "titulo",
        "artista",
        "ano_lancamento",
        "genero",
        "nota",
        "avaliado_em",
    ]
    list_filter = ["genero", "nota", "artista"]
    search_fields = ["titulo", "artista__nome"]
    # Preenchido em save_model, com a mesma regra da API.
    readonly_fields = ["avaliado_em"]

    def save_model(
        self, request: HttpRequest, obj: Album, form: ModelForm, change: bool
    ) -> None:
        # O admin não passa pelo serializer. Aqui obj já tem a nota nova; a antiga
        # está em form.initial (None quando o álbum está sendo criado).
        obj.avaliado_em = calcular_avaliado_em(
            nota=obj.nota,
            nota_anterior=form.initial.get("nota"),
            avaliado_em=obj.avaliado_em,
        )
        super().save_model(request, obj, form, change)
