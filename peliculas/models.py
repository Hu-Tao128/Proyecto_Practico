from django.db import models


class Genero(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = "Genero"
        verbose_name_plural = "Generos"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Director(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Actor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Pelicula(models.Model):
    titulo = models.CharField(max_length=200)
    sinopsis = models.TextField(blank=True)
    anio_estreno = models.PositiveIntegerField()
    duracion_minutos = models.PositiveIntegerField()
    genero = models.ForeignKey(
        Genero,
        on_delete=models.PROTECT,
        related_name="peliculas",
    )
    director = models.ForeignKey(
        Director,
        on_delete=models.PROTECT,
        related_name="peliculas",
    )
    actores = models.ManyToManyField(
        Actor,
        through="PeliculaActor",
        related_name="peliculas",
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["titulo"]

    def __str__(self):
        return self.titulo


class PeliculaActor(models.Model):
    pelicula = models.ForeignKey(
        Pelicula,
        on_delete=models.CASCADE,
        related_name="reparto",
    )
    actor = models.ForeignKey(
        Actor,
        on_delete=models.CASCADE,
        related_name="participaciones",
    )
    personaje = models.CharField(max_length=150, blank=True)

    class Meta:
        verbose_name = "Pelicula actor"
        verbose_name_plural = "Peliculas actores"
        constraints = [
            models.UniqueConstraint(
                fields=["pelicula", "actor"],
                name="unique_actor_por_pelicula",
            )
        ]
        ordering = ["pelicula__titulo", "actor__apellido", "actor__nombre"]

    def __str__(self):
        if self.personaje:
            return f"{self.actor} en {self.pelicula} como {self.personaje}"
        return f"{self.actor} en {self.pelicula}"
