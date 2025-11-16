from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .models import UserAccount
from .serializers import UserAccountSerializer

class UserAccountView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user
        if user.is_admin or user.is_editor:
            try:
                user_account = UserAccount.objects.get(user=user)
                serializer = UserAccountSerializer(user_account)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except UserAccount.DoesNotExist:
                return Response({"error": "User account not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response({"error": "Permission denied."}, status=status.HTTP_403_FORBIDDEN)

    def post(self, request, *args, **kwargs):
        user = request.user
        if user.is_admin or user.is_editor:
            serializer = UserAccountSerializer(data=request.data)
            if serializer.is_valid():
                user_account = UserAccount.objects.get(user=user)
                for attr, value in serializer.validated_data.items():
                    setattr(user_account, attr, value)
                user_account.save()
                return Response({"message": "User account updated successfully."}, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Permission denied."}, status=status.HTTP_403_FORBIDDEN)