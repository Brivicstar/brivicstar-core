from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import InstitutionalAudit
from .serializers import InstitutionalAuditSerializer

class LeadCaptureAuditView(APIView):
    """
    Receives free audit submissions directly from the NextGen Edu Solutions landing page.
    """
    def post(self, request, format=None):
        serializer = InstitutionalAuditSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "Success",
                "message": "Institutional audit logged successfully. NextGen Consultant AI notified.",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)