from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import Deferral, Supplier, Client, PurchaseOrder, Expense, ApiKey, Note
from .serializers import DeferralSerializer, SupplierSerializer, ClientSerializer, PurchaseOrderSerializer, ExpenseSerializer, ApiKeySerializer, NoteSerializer

class GetJobNoteView(viewsets.ViewSet):
    def retrieve(self, request, pk=None):
        try:
            note = Note.objects.get(pk=pk)
            serializer = NoteSerializer(note)
            return Response(serializer.data)
        except Note.DoesNotExist:
            return Response({"error": "Job note not found."}, status=status.HTTP_404_NOT_FOUND)

class GetJobNoteHistoryView(viewsets.ViewSet):
    def retrieve(self, request, pk=None):
        try:
            notes = Note.objects.filter(job_id=pk)
            serializer = NoteSerializer(notes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class SubmitDeferralNoteView(viewsets.ViewSet):
    def create(self, request):
        serializer = DeferralSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ProcessDeferralItemsView(viewsets.ViewSet):
    def create(self, request):
        # Logic to process deferral items
        # Assuming request.data contains necessary information
        # Implement validation and processing logic here
        return Response({"message": "Deferral items processed."}, status=status.HTTP_200_OK)

class UpdateDeferredStatusView(viewsets.ViewSet):
    def update(self, request, pk=None):
        try:
            deferral = Deferral.objects.get(pk=pk)
            serializer = DeferralSerializer(deferral, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Deferral.DoesNotExist:
            return Response({"error": "Deferral not found."}, status=status.HTTP_404_NOT_FOUND)

class FundsViewSet(viewsets.ModelViewSet):
    queryset = Deferral.objects.all()
    serializer_class = DeferralSerializer

class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

    def list(self, request):
        suppliers = self.queryset.filter(geographical_filter=request.query_params.get('geo'))
        serializer = self.get_serializer(suppliers, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = SupplierSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        try:
            supplier = Supplier.objects.get(pk=pk)
            serializer = SupplierSerializer(supplier, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Supplier.DoesNotExist:
            return Response({"error": "Supplier not found."}, status=status.HTTP_404_NOT_FOUND)

    def partial_update(self, request, pk=None):
        try:
            supplier = Supplier.objects.get(pk=pk)
            serializer = SupplierSerializer(supplier, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Supplier.DoesNotExist:
            return Response({"error": "Supplier not found."}, status=status.HTTP_404_NOT_FOUND)

    def archive(self, request, pk=None):
        try:
            supplier = Supplier.objects.get(pk=pk)
            supplier.is_archived = True
            supplier.save()
            return Response({"message": "Supplier archived."}, status=status.HTTP_200_OK)
        except Supplier.DoesNotExist:
            return Response({"error": "Supplier not found."}, status=status.HTTP_404_NOT_FOUND)

    def matches(self, request):
        name = request.query_params.get('name')
        suppliers = Supplier.objects.filter(name__icontains=name)
        serializer = SupplierSerializer(suppliers, many=True)
        return Response(serializer.data)

    def category_history(self, request, pk=None):
        # Logic to retrieve category change history for a supplier
        return Response({"message": "Category history retrieved."}, status=status.HTTP_200_OK)

class CreateNote(viewsets.ViewSet):
    def create(self, request):
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ReadNotes(viewsets.ViewSet):
    def list(self, request):
        notes = Note.objects.all()
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data)

class UpdateNote(viewsets.ViewSet):
    def update(self, request, pk=None):
        try:
            note = Note.objects.get(pk=pk)
            serializer = NoteSerializer(note, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Note.DoesNotExist:
            return Response({"error": "Note not found."}, status=status.HTTP_404_NOT_FOUND)

class DeleteNote(viewsets.ViewSet):
    def destroy(self, request, pk=None):
        try:
            note = Note.objects.get(pk=pk)
            note.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Note.DoesNotExist:
            return Response({"error": "Note not found."}, status=status.HTTP_404_NOT_FOUND)

class ApiKeyViewSet(viewsets.ModelViewSet):
    queryset = ApiKey.objects.all()
    serializer_class = ApiKeySerializer

    def create(self, request):
        serializer = ApiKeySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        try:
            api_key = ApiKey.objects.get(pk=pk)
            serializer = ApiKeySerializer(api_key, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ApiKey.DoesNotExist:
            return Response({"error": "API key not found."}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        try:
            api_key = ApiKey.objects.get(pk=pk)
            api_key.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ApiKey.DoesNotExist:
            return Response({"error": "API key not found."}, status=status.HTTP_404_NOT_FOUND)

class ExportView(viewsets.ViewSet):
    def get(self, request):
        export_type = request.query_params.get('type')
        if export_type not in ['csv', 'json']:
            return Response({"error": "Invalid export type."}, status=status.HTTP_400_BAD_REQUEST)
        # Logic to handle export functionality
        return Response({"message": f"{export_type} export initiated."}, status=status.HTTP_200_OK)

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer

    def list(self, request):
        clients = self.queryset.all()
        serializer = ClientSerializer(clients, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = ClientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        try:
            client = Client.objects.get(pk=pk)
            client.is_active = False
            client.save()
            return Response({"message": "Client marked as inactive."}, status=status.HTTP_200_OK)
        except Client.DoesNotExist:
            return Response({"error": "Client not found."}, status=status.HTTP_404_NOT_FOUND)

class PurchaseOrderViewSet(viewsets.ModelViewSet):
    queryset = PurchaseOrder.objects.all()
    serializer_class = PurchaseOrderSerializer

    def approve(self, request, pk=None):
        try:
            purchase_order = PurchaseOrder.objects.get(pk=pk)
            purchase_order.status = 'approved'
            purchase_order.save()
            return Response({"message": "Purchase order approved."}, status=status.HTTP_200_OK)
        except PurchaseOrder.DoesNotExist:
            return Response({"error": "Purchase order not found."}, status=status.HTTP_404_NOT_FOUND)

    def issue(self, request, pk=None):
        try:
            purchase_order = PurchaseOrder.objects.get(pk=pk)
            purchase_order.status = 'issued'
            purchase_order.save()
            return Response({"message": "Purchase order issued."}, status=status.HTTP_200_OK)
        except PurchaseOrder.DoesNotExist:
            return Response({"error": "Purchase order not found."}, status=status.HTTP_404_NOT_FOUND)

    def cancel(self, request, pk=None):
        try:
            purchase_order = PurchaseOrder.objects.get(pk=pk)
            purchase_order.status = 'canceled'
            purchase_order.save()
            return Response({"message": "Purchase order canceled."}, status=status.HTTP_200_OK)
        except PurchaseOrder.DoesNotExist:
            return Response({"error": "Purchase order not found."}, status=status.HTTP_404_NOT_FOUND)

class ExpensesViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer

class JobsView(viewsets.ViewSet):
    def list(self, request):
        # Logic for open projects and summarized job expenses
        return Response({"message": "Open projects and summarized job expenses."}, status=status.HTTP_200_OK)

class SuppliersView(viewsets.ViewSet):
    def list(self, request):
        # Logic for suppliers
        return Response({"message": "List of suppliers."}, status=status.HTTP_200_OK)

class ExpenseItemsView(viewsets.ViewSet):
    def list(self, request):
        # Logic for expense items
        return Response({"message": "List of expense items."}, status=status.HTTP_200_OK)