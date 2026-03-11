# from rest_framework.test import APITestCase
# from rest_framework import status
# from django.utils import timezone
# from Apps.users.models import User
# from Apps.work_sessions.models import WorkSession


# class WorkSessionTest(APITestCase):

#     def setUp(self):
#         self.user = User.objects.create_user(
#             username="emp1",
#             password="password123",
#             role="employee"
#         )

#         response = self.client.post("/api/login/", {
#             "username": "emp1",
#             "password": "password123"
#         })

#         self.token = response.data["access"]

#         self.client.credentials(
#             HTTP_AUTHORIZATION="Bearer " + self.token
#         )

#     def test_start_session(self):
#         response = self.client.post("/api/work/start/")
#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertEqual(WorkSession.objects.count(), 1)
#         self.assertIsNone(WorkSession.objects.first().end_time)
#         print("Work Session Started Successfully.")

#     def test_cannot_start_if_active_exists(self):
#         self.client.post("/api/work/start/")
#         response = self.client.post("/api/work/start/")
#         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
#         self.assertEqual(WorkSession.objects.count(), 1)
#         print("Already Active Work Session Present")

#     def test_cannot_end_without_active_session(self):
#         response = self.client.post("/api/work/end/")
#         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
#         print("No Active Work Session Found.")

#     def test_end_session_success(self):
#         self.client.post("/api/work/start/")
#         response = self.client.post("/api/work/end/")
#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         session = WorkSession.objects.first()
#         self.assertIsNotNone(session.end_time)
#         print("Work Session Ended Successfully.")

#     def test_my_sessions(self):
#         WorkSession.objects.create(
#             user=self.user,
#             start_time=timezone.now()
#         )
#         response = self.client.get("/api/work/my-sessions/")
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data), 1)
#         print("Users Work Session Listed Successfully.")
    
#     def test_unauthenticated_access(self):
#         self.client.credentials()  
#         response = self.client.post("/api/work/start/")

#         self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
#         print("Unauthorized User Cant Start Work Session.")