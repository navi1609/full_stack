from rest_framework.test import APITestCase
from rest_framework import status
from users.models import User
from tasks.models import Task

class TaskModuleTest(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="admin1",
            password="admin123",
            role="admin"
        )

        self.emp1 = User.objects.create_user(
            username="emp1",
            password="password123",
            role="employee"
        )

        self.emp2 = User.objects.create_user(
            username="emp2",
            password="password123",
            role="employee"
        )

        response = self.client.post("/api/login/", {
            "username": "admin1",
            "password": "admin123"
        })
        self.admin_token = response.data["access"]


        response = self.client.post("/api/login/", {
            "username": "emp1",
            "password": "password123"
        })
        self.emp1_token = response.data["access"]


        response = self.client.post("/api/login/", {
            "username": "emp2",
            "password": "password123"
        })
        self.emp2_token = response.data["access"]

    def test_admin_can_assign_task(self):
        self.client.credentials(
            HTTP_AUTHORIZATION="Bearer " + self.admin_token
        )

        data = {
            "title": "Test Task",
            "description": "Testing",
            "assigned_to": self.emp1.id,
            "priority": "high",
            "deadline": "2026-03-01"
        }

        response = self.client.post("/api/tasks/admin/assign-task/", data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 1)
        print("Admin Assigned Tasked Successfully.")

    def test_employee_cannot_assign_task(self):
        self.client.credentials(
            HTTP_AUTHORIZATION="Bearer " + self.emp1_token
        )

        data = {
            "title": "Invalid Task",
            "description": "Should fail",
            "assigned_to": self.emp1.id,
            "priority": "high",
            "deadline": "2026-03-01"
        }

        response = self.client.post("/api/tasks/admin/assign-task/", data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_unauthenticated_cannot_assign_task(self):
        response = self.client.post("/api/tasks/admin/assign-task/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_employee_sees_only_own_tasks(self):
        Task.objects.create(
            title="Task 1",
            description="Desc",
            assigned_to=self.emp1
        )

        Task.objects.create(
            title="Task 2",
            description="Desc",
            assigned_to=self.emp2
        )

        self.client.credentials(
            HTTP_AUTHORIZATION="Bearer " + self.emp1_token
        )

        response = self.client.get("/api/tasks/my-tasks/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_employee_can_complete_own_task(self):
        task = Task.objects.create(
            title="Complete Me",
            description="Desc",
            assigned_to=self.emp1,
            status="pending"
        )

        self.client.credentials(
            HTTP_AUTHORIZATION="Bearer " + self.emp1_token
        )

        response = self.client.patch(
            f"/api/tasks/{task.id}/complete/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        task.refresh_from_db()
        self.assertEqual(task.status, "completed")

    def test_employee_cannot_complete_other_task(self):
        task = Task.objects.create(
            title="Other Task",
            description="Desc",
            assigned_to=self.emp2,
            status="pending"
        )

        self.client.credentials(
            HTTP_AUTHORIZATION="Bearer " + self.emp1_token
        )

        response = self.client.patch(
            f"/api/tasks/{task.id}/complete/"
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)