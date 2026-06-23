from rest_framework import serializers

from .models import Actor, Director, Genero, Pelicula, PeliculaActor


class GeneroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genero
        fields = "__all__"


class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = "__all__"


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = "__all__"


class PeliculaActorSerializer(serializers.ModelSerializer):
    pelicula_titulo = serializers.CharField(source="pelicula.titulo", read_only=True)
    actor_nombre = serializers.SerializerMethodField()

    class Meta:
        model = PeliculaActor
        fields = [
            "id",
            "pelicula",
            "pelicula_titulo",
            "actor",
            "actor_nombre",
            "personaje",
        ]

    def get_actor_nombre(self, obj):
        return str(obj.actor)


class PeliculaSerializer(serializers.ModelSerializer):
    genero_nombre = serializers.CharField(source="genero.nombre", read_only=True)
    director_nombre = serializers.SerializerMethodField()
    reparto = PeliculaActorSerializer(many=True, read_only=True)

    class Meta:
        model = Pelicula
        fields = [
            "id",
            "titulo",
            "sinopsis",
            "anio_estreno",
            "duracion_minutos",
            "genero",
            "genero_nombre",
            "director",
            "director_nombre",
            "reparto",
            "fecha_creacion",
            "fecha_actualizacion",
        ]
        read_only_fields = ["fecha_creacion", "fecha_actualizacion"]

    def get_director_nombre(self, obj):
        return str(obj.director)
