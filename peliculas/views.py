from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets

from .models import Actor, Director, Genero, Pelicula, PeliculaActor
from .serializers import (
    ActorSerializer,
    DirectorSerializer,
    GeneroSerializer,
    PeliculaActorSerializer,
    PeliculaSerializer,
)


class GeneroViewSet(viewsets.ModelViewSet):
    queryset = Genero.objects.all()
    serializer_class = GeneroSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre"]
    ordering_fields = ["nombre"]


class DirectorViewSet(viewsets.ModelViewSet):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre", "apellido", "nacionalidad"]
    ordering_fields = ["nombre", "apellido", "nacionalidad"]


class ActorViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre", "apellido", "nacionalidad"]
    ordering_fields = ["nombre", "apellido", "nacionalidad"]


class PeliculaViewSet(viewsets.ModelViewSet):
    queryset = (
        Pelicula.objects.select_related("genero", "director")
        .prefetch_related("reparto__actor")
        .all()
    )
    serializer_class = PeliculaSerializer
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_fields = ["genero", "director", "anio_estreno"]
    search_fields = ["titulo", "sinopsis", "director__nombre", "director__apellido"]
    ordering_fields = ["titulo", "anio_estreno", "duracion_minutos"]


class PeliculaActorViewSet(viewsets.ModelViewSet):
    queryset = PeliculaActor.objects.select_related("pelicula", "actor").all()
    serializer_class = PeliculaActorSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ["pelicula", "actor"]
    ordering_fields = ["pelicula", "actor"]
