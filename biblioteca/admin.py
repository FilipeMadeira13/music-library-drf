from django.contrib import admin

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
    # Por enquanto só o serializer preenche a data; no admin isso vem na T27.
    readonly_fields = ["avaliado_em"]
