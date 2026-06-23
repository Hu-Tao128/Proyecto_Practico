import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Actor",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=100)),
                ("apellido", models.CharField(max_length=100)),
                ("nacionalidad", models.CharField(blank=True, max_length=100)),
                ("fecha_nacimiento", models.DateField(blank=True, null=True)),
            ],
            options={
                "ordering": ["apellido", "nombre"],
            },
        ),
        migrations.CreateModel(
            name="Director",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=100)),
                ("apellido", models.CharField(max_length=100)),
                ("nacionalidad", models.CharField(blank=True, max_length=100)),
                ("fecha_nacimiento", models.DateField(blank=True, null=True)),
            ],
            options={
                "ordering": ["apellido", "nombre"],
            },
        ),
        migrations.CreateModel(
            name="Genero",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=100, unique=True)),
                ("descripcion", models.TextField(blank=True)),
            ],
            options={
                "verbose_name": "Genero",
                "verbose_name_plural": "Generos",
                "ordering": ["nombre"],
            },
        ),
        migrations.CreateModel(
            name="Pelicula",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("titulo", models.CharField(max_length=200)),
                ("sinopsis", models.TextField(blank=True)),
                ("anio_estreno", models.PositiveIntegerField()),
                ("duracion_minutos", models.PositiveIntegerField()),
                ("fecha_creacion", models.DateTimeField(auto_now_add=True)),
                ("fecha_actualizacion", models.DateTimeField(auto_now=True)),
                ("director", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="peliculas", to="peliculas.director")),
                ("genero", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="peliculas", to="peliculas.genero")),
            ],
            options={
                "ordering": ["titulo"],
            },
        ),
        migrations.CreateModel(
            name="PeliculaActor",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("personaje", models.CharField(blank=True, max_length=150)),
                ("actor", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="participaciones", to="peliculas.actor")),
                ("pelicula", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="reparto", to="peliculas.pelicula")),
            ],
            options={
                "verbose_name": "Pelicula actor",
                "verbose_name_plural": "Peliculas actores",
                "ordering": ["pelicula__titulo", "actor__apellido", "actor__nombre"],
            },
        ),
        migrations.AddField(
            model_name="pelicula",
            name="actores",
            field=models.ManyToManyField(related_name="peliculas", through="peliculas.PeliculaActor", to="peliculas.actor"),
        ),
        migrations.AddConstraint(
            model_name="peliculaactor",
            constraint=models.UniqueConstraint(fields=("pelicula", "actor"), name="unique_actor_por_pelicula"),
        ),
    ]
