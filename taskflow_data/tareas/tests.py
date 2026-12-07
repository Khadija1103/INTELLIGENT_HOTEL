
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase

from .models import Tarea


class TareaWebTests(TestCase):

    def setUp(self):
        self.usuario = User.objects.create_user(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

    def test_listado_publico_carga(self):
        response = self.client.get(reverse("listar"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "tareas/listar.html")

    def test_usuario_sin_sesion_no_puede_crear(self):
        response = self.client.post(
            reverse("crear"),
            {"descripcion": "Preparar informe"}
        )

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('crear')}"
        )
        self.assertFalse(Tarea.objects.exists())

    def test_usuario_autenticado_puede_crear(self):
        self.client.login(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

        response = self.client.post(
            reverse("crear"),
            {"descripcion": "Preparar informe"}
        )

        self.assertRedirects(response, reverse("listar"))
        self.assertTrue(
            Tarea.objects.filter(
                descripcion="Preparar informe"
            ).exists()
        )

    def test_no_permite_descripcion_vacia(self):
        self.client.login(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

        response = self.client.post(
            reverse("crear"),
            {"descripcion": "   "}
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Tarea.objects.exists())

    def test_no_permite_descripcion_mayor_a_255_caracteres(self):
        self.client.login(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

        response = self.client.post(
            reverse("crear"),
            {"descripcion": "A" * 256}
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Tarea.objects.exists())


class TareaAPITests(APITestCase):

    def setUp(self):
        self.usuario = User.objects.create_user(
            username="api_prueba",
            password="ClaveSegura123!"
        )

    def test_listar_tareas_publicamente(self):
        Tarea.objects.create(descripcion="Tarea API")

        response = self.client.get("/api/tareas/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(response.data), 1)

    def test_consultar_tarea_publicamente(self):
        tarea = Tarea.objects.create(
            descripcion="Consultar tarea"
        )

        response = self.client.get(
            f"/api/tareas/{tarea.id}/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_usuario_sin_autenticar_no_puede_crear(self):
        response = self.client.post(
            "/api/tareas/",
            {
                "descripcion": "Crear desde API",
                "estado": "pendiente"
            },
            format="json"
        )

        self.assertIn(response.status_code, [401, 403])
        self.assertFalse(
            Tarea.objects.filter(
                descripcion="Crear desde API"
            ).exists()
        )

    def test_usuario_autenticado_puede_crear(self):
        self.client.force_authenticate(user=self.usuario)

        response = self.client.post(
            "/api/tareas/",
            {
                "descripcion": "Crear desde API",
                "estado": "pendiente"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )
        self.assertTrue(
            Tarea.objects.filter(
                descripcion="Crear desde API"
            ).exists()
        )

    def test_usuario_autenticado_puede_actualizar(self):
        tarea = Tarea.objects.create(
            descripcion="Tarea para actualizar"
        )

        self.client.force_authenticate(user=self.usuario)

        response = self.client.patch(
            f"/api/tareas/{tarea.id}/",
            {"estado": "completada"},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        tarea.refresh_from_db()
        self.assertEqual(tarea.estado, "completada")

    def test_usuario_sin_autenticar_no_puede_eliminar(self):
        tarea = Tarea.objects.create(
            descripcion="Tarea protegida"
        )

        response = self.client.delete(
            f"/api/tareas/{tarea.id}/"
        )

        self.assertIn(response.status_code, [401, 403])
        self.assertTrue(
            Tarea.objects.filter(id=tarea.id).exists()
        )

    def test_usuario_autenticado_puede_eliminar(self):
        tarea = Tarea.objects.create(
            descripcion="Tarea para eliminar"
        )

        self.client.force_authenticate(user=self.usuario)

        response = self.client.delete(
            f"/api/tareas/{tarea.id}/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )
        self.assertFalse(
            Tarea.objects.filter(id=tarea.id).exists()
        )
    def test_api_rechaza_descripcion_vacia_o_con_espacios(self):
        self.client.force_authenticate(user=self.usuario)

        response = self.client.post(
            "/api/tareas/",
            {"descripcion": "   ", "estado": "pendiente"},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(Tarea.objects.exists())

    def test_api_rechaza_descripcion_mayor_a_255_caracteres(self):
        self.client.force_authenticate(user=self.usuario)

        response = self.client.post(
            "/api/tareas/",
            {"descripcion": "A" * 256, "estado": "pendiente"},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(Tarea.objects.exists())

    def test_api_elimina_espacios_exteriores_de_descripcion(self):
        self.client.force_authenticate(user=self.usuario)

        response = self.client.post(
            "/api/tareas/",
            {"descripcion": "  Preparar informe  ", "estado": "pendiente"},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["descripcion"], "Preparar informe")
