from rest_framework.routers import DefaultRouter

from .views import (
    ActorViewSet,
    DirectorViewSet,
    GeneroViewSet,
    PeliculaActorViewSet,
    PeliculaViewSet,
)

router = DefaultRouter()
router.register("peliculas", PeliculaViewSet, basename="pelicula")
router.register("generos", GeneroViewSet, basename="genero")
router.register("directores", DirectorViewSet, basename="director")
router.register("actores", ActorViewSet, basename="actor")
router.register("pelicula-actores", PeliculaActorViewSet, basename="pelicula-actor")

urlpatterns = router.urls
