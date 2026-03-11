# from rest_framework.test import APITestCase
# from rest_framework import status
# from Apps.users.models import User


# class UserAuthenticationTest(APITestCase):

#     def setUp(self):
#         self.employee = User.objects.create_user(
#             username="employee1",
#             password="password123",
#             role="employee",
#             email="employee@gmail.com",
#             department="IT"
#         )

#         self.admin = User.objects.create_user(
#             username="admin1",
#             password="admin123",
#             role="admin",
#             email="admin@gmail.com",
#             department="IT"
#         )

#     def test_user_registration(self):
#         data = {
#             "username": "newuser",
#             "password": "newpassword123",
#             "role": "employee",
#             "email":"employee@gmail.com",
#             "department":"IT"
#         }

#         response = self.client.post("/api/register/", data)

#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertEqual(User.objects.filter(username="newuser").exists(), True)
#         print("User Has Successfully Registered")


#     def test_admin_registration(self):
#         data = {
#             "username": "newadmin",
#             "password": "adminpass123",
#             "role": "admin",
#             "email":"admin@gmail.com",
#             "department":"IT"
#         }

#         response = self.client.post("/api/register/", data)

#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertEqual(User.objects.filter(username="newadmin").exists(), True)
#         print("Admin Has Successfully Registered")

#     def test_user_login(self):
#         data = {
#             "username": "employee1",
#             "password": "password123"
#         }
#         response = self.client.post("/api/login/", data)
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertIn("access", response.data)
#         print("User Has Successfully Logged In")


#     def test_admin_login(self):
#         data = {
#             "username": "admin1",
#             "password": "admin123"
#         }

#         response = self.client.post("/api/login/", data)
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertIn("access", response.data)
#         print("Admin Has Successfully Logged In")

#     def test_login_with_wrong_password(self):
#         data = {
#             "username": "employee1",
#             "password": "wrongpassword"
#         }
#         response = self.client.post("/api/login/", data)
#         self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
#         print("Login Falied..")


#     def test_unauthenticated_access(self):
#         response = self.client.get("/api/task/my-tasks/")
#         self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
#         print("Access Denied!")

    