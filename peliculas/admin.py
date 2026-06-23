from django.contrib import admin

from .models import Actor, Director, Genero, Pelicula, PeliculaActor


@admin.register(Genero)
class GeneroAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre")
    search_fields = ("nombre",)


@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "apellido", "nacionalidad")
    search_fields = ("nombre", "apellido", "nacionalidad")


@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "apellido", "nacionalidad")
    search_fields = ("nombre", "apellido", "nacionalidad")


class PeliculaActorInline(admin.TabularInline):
    model = PeliculaActor
    extra = 1


@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "anio_estreno", "genero", "director")
    list_filter = ("genero", "anio_estreno")
    search_fields = ("titulo", "sinopsis", "director__nombre", "director__apellido")
    inlines = [PeliculaActorInline]


@admin.register(PeliculaActor)
class PeliculaActorAdmin(admin.ModelAdmin):
    list_display = ("id", "pelicula", "actor", "personaje")
    list_filter = ("pelicula", "actor")
    search_fields = ("pelicula__titulo", "actor__nombre", "actor__apellido", "personaje")
