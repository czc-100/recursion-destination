from django.db import models

class TimeEntry(models.Model):
    employee_id = models.IntegerField()
    project_id = models.IntegerField()
    hours_worked = models.DecimalField(max_digits=5, decimal_places=2)
    date = models.DateField()

    class Meta:
        db_table = 'time_entries'

    def __str__(self):
        return f'TimeEntry(employee_id={self.employee_id}, project_id={self.project_id}, hours_worked={self.hours_worked}, date={self.date})'

class SupplierEvaluation(models.Model):
    supplier_id = models.IntegerField()
    evaluation_date = models.DateField()
    score = models.IntegerField()
    comments = models.TextField()

    class Meta:
        db_table = 'supplier_evaluations'

    def __str__(self):
        return f'SupplierEvaluation(supplier_id={self.supplier_id}, evaluation_date={self.evaluation_date}, score={self.score})'

class JobRate(models.Model):
    job_title = models.CharField(max_length=100)
    rate = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'job_rates'

    def __str__(self):
        return f'JobRate(job_title={self.job_title}, rate={self.rate})'

class TimeEntryManager(models.Manager):
    def filter_by_employee(self, employee_id):
        return self.filter(employee_id=employee_id)

    def filter_by_project(self, project_id):
        return self.filter(project_id=project_id)

class SupplierEvaluationManager(models.Manager):
    def filter_by_supplier(self, supplier_id):
        return self.filter(supplier_id=supplier_id)

class JobRateManager(models.Manager):
    def get_rate_by_job_title(self, job_title):
        return self.filter(job_title=job_title).first()