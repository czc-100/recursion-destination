from django.http import HttpResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import permission_required
import csv
from .models import TimeEntry, SupplierEvaluation, JobRate

class ExportView(View):

    @method_decorator(permission_required('app.view_timeentry'))
    def get_time_entries(self, request):
        time_entries = TimeEntry.objects.all()
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="time_entries.csv"'
        writer = csv.writer(response)
        writer.writerow(['ID', 'Description', 'Hours', 'Date'])
        for entry in time_entries:
            writer.writerow([entry.id, entry.description, entry.hours, entry.date])
        return response

    @method_decorator(permission_required('app.view_supplievaluation'))
    def get_supplier_evaluations(self, request):
        evaluations = SupplierEvaluation.objects.all()
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="supplier_evaluations.csv"'
        writer = csv.writer(response)
        writer.writerow(['ID', 'Supplier Name', 'Rating', 'Comments'])
        for evaluation in evaluations:
            writer.writerow([evaluation.id, evaluation.supplier_name, evaluation.rating, evaluation.comments])
        return response

    @method_decorator(permission_required('app.view_jobrate'))
    def get_job_rates(self, request):
        job_rates = JobRate.objects.all()
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="job_rates.csv"'
        writer = csv.writer(response)
        writer.writerow(['ID', 'Job Title', 'Rate'])
        for rate in job_rates:
            writer.writerow([rate.id, rate.job_title, rate.rate])
        return response

    def get(self, request, export_type):
        if export_type == 'time_entries':
            return self.get_time_entries(request)
        elif export_type == 'supplier_evaluations':
            return self.get_supplier_evaluations(request)
        elif export_type == 'job_rates':
            return self.get_job_rates(request)
        else:
            return HttpResponse(status=404)