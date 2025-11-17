from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Invoice, InvoiceLineItem
from .serializers import InvoiceSerializer, InvoiceLineItemSerializer
from django.db import transaction
from rest_framework.exceptions import ValidationError

class InvoiceCreateView(generics.CreateAPIView):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        invoice = serializer.save()
        return Response({"success": True, "invoice_id": invoice.id}, status=status.HTTP_201_CREATED)

class InvoiceLineItemView(generics.GenericAPIView):
    serializer_class = InvoiceLineItemSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        with transaction.atomic():
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            line_item = serializer.save()
            return Response({"success": True, "line_item_id": line_item.id}, status=status.HTTP_201_CREATED)

    def put(self, request, *args, **kwargs):
        line_item = self.get_object()
        serializer = self.get_serializer(line_item, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"success": True}, status=status.HTTP_200_OK)

    def delete(self, request, *args, **kwargs):
        line_item = self.get_object()
        line_item.delete()
        return Response({"success": True}, status=status.HTTP_204_NO_CONTENT)

class InvoiceRetrieveView(generics.RetrieveAPIView):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        invoice = self.get_object()
        serializer = self.get_serializer(invoice)
        return Response(serializer.data, status=status.HTTP_200_OK)

class InvoiceApprovalView(generics.UpdateAPIView):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated]

    def update(self, request, *args, **kwargs):
        invoice = self.get_object()
        if invoice.is_approved:
            raise ValidationError("Invoice has already been approved.")
        invoice.is_approved = True
        invoice.save()
        return Response({"success": True}, status=status.HTTP_200_OK)

class InvoiceClearView(generics.UpdateAPIView):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated]

    def update(self, request, *args, **kwargs):
        invoice = self.get_object()
        if not self.has_clear_permission(request.user, invoice):
            return Response({"error": "Unauthorized to clear this invoice."}, status=status.HTTP_403_FORBIDDEN)
        invoice.clear()
        return Response({"success": True}, status=status.HTTP_200_OK)

    def has_clear_permission(self, user, invoice):
        # Implement your authorization logic here
        return True