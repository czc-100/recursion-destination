from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import TimeEntry, TaskNote
from .serializers import TimeEntrySerializer, TaskNoteSerializer
from django.utils import timezone
from datetime import timedelta
from rest_framework import permissions

class TimeEntryViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request):
        worker_id = request.user.id
        five_days_ago = timezone.now() - timedelta(days=5)
        time_entries = TimeEntry.objects.filter(worker_id=worker_id, date__gte=five_days_ago, task__is_active=True)
        
        total_entries = time_entries.count()
        completed_entries = time_entries.filter(status='completed').count()
        progress_percentage = (completed_entries / total_entries * 100) if total_entries > 0 else 0

        serialized_entries = TimeEntrySerializer(time_entries, many=True)
        return Response({
            'progress_percentage': progress_percentage,
            'time_entries': serialized_entries.data
        }, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'])
    def mark_complete(self, request):
        week = request.data.get('week')
        year = request.data.get('year')

        if not week or not year:
            return Response({'error': 'Week and year are required.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            time_entries = TimeEntry.objects.filter(worker_id=request.user.id, date__week=week, date__year=year)
            time_entries.update(status='completed')
            return Response({'message': 'Time entries marked as complete.'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @action(detail=False, methods=['get'])
    def task_notes(self, request):
        worker_id = request.user.id
        task_notes = TaskNote.objects.filter(worker_id=worker_id)
        serialized_notes = TaskNoteSerializer(task_notes, many=True)
        return Response(serialized_notes.data, status=status.HTTP_200_OK)