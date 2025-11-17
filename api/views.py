from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import Deferral, Supplier, Client, PurchaseOrder, Expense, ApiKey, Note
from .serializers import DeferralSerializer, SupplierSerializer, ClientSerializer, PurchaseOrderSerializer, ExpenseSerializer, ApiKeySerializer, NoteSerializer

class BranchesViewSet(viewsets.ViewSet):
    def update_job_rate(self, request):
        # Logic to update job rate
        return Response({"message": "Job rate updated."}, status=status.HTTP_200_OK)

    def retrieve_job_rates(self, request):
        # Logic to retrieve job rates
        return Response({"message": "Job rates retrieved."}, status=status.HTTP_200_OK)

class DeferralViewSet(viewsets.ViewSet):
    def retrieve_job_notes(self, request):
        # Logic to retrieve job notes
        return Response({"message": "Job notes retrieved."}, status=status.HTTP_200_OK)

    def retrieve_job_note_history(self, request):
        # Logic to retrieve job note history
        return Response({"message": "Job note history retrieved."}, status=status.HTTP_200_OK)

    def submit_deferral_note(self, request):
        serializer = DeferralSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def process_deferral_items(self, request):
        # Logic to process deferral items
        return Response({"message": "Deferral items processed."}, status=status.HTTP_200_OK)

    def update_deferred_status(self, request, pk=None):
        try:
            deferral = Deferral.objects.get(pk=pk)
            serializer = DeferralSerializer(deferral, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Deferral.DoesNotExist:
            return Response({"error": "Deferral not found."}, status=status.HTTP_404_NOT_FOUND)

class StaffViewSet(viewsets.ViewSet):
    def get_active_staff(self, request):
        # Logic to get active staff
        return Response({"message": "Active staff retrieved."}, status=status.HTTP_200_OK)

    def get_chargeable_hours(self, request):
        # Logic to get chargeable hours
        return Response({"message": "Chargeable hours retrieved."}, status=status.HTTP_200_OK)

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

class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer

    def create(self, request):
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def list(self, request):
        notes = self.queryset.all()
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data)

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

    def destroy(self, request, pk=None):
        try:
            note = Note.objects.get(pk=pk)
            note.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Note.DoesNotExist:
            return Response({"error": "Note not found."}, status=status.HTTP_404_NOT_FOUND)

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

class JobsViewSet(viewsets.ViewSet):
    def retrieve_open_projects(self, request):
        # Logic to retrieve open projects
        return Response({"message": "Open projects retrieved."}, status=status.HTTP_200_OK)

    def summarize_job_expenses(self, request):
        # Logic to summarize job expenses
        return Response({"message": "Job expenses summarized."}, status=status.HTTP_200_OK)

class ExpenseItemsViewSet(viewsets.ViewSet):
    def list(self, request):
        # Logic for expense items
        return Response({"message": "List of expense items."}, status=status.HTTP_200_OK)