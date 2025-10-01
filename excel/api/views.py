# views.py
from rest_framework import generics, permissions
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.contrib.auth.models import User
from .models import ExcelFile
from .serializers import RegisterSerializer, UserSerializer, ExcelFileSerializer
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
import openpyxl
from rest_framework.parsers import MultiPartParser, FormParser

# Profile
class ProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

# Upload Excel
class ExcelUploadView(generics.ListCreateAPIView):
    serializer_class = ExcelFileSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        return ExcelFile.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        excel_file = serializer.save(owner=self.request.user)
        # Parse the uploaded Excel file and store data in JSONField
        file_path = excel_file.file.path
        wb = openpyxl.load_workbook(file_path)
        sheet = wb.active
        data = []
        headers = []
        for i, row in enumerate(sheet.iter_rows(values_only=True)):
            if i == 0:
                headers = list(row)
            else:
                row_data = {headers[j]: row[j] for j in range(len(headers))}
                data.append(row_data)
        excel_file.data = data
        excel_file.save()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class LoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                })
        else:
            return Response({"error": "Invalid credentials"})
