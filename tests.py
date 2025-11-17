import pytest
from rest_framework import status
from rest_framework.test import APIClient
from django.urls import reverse
from .models import User, Project, Currency, Budget, Task, TimeEntry, Client, JobSource

@pytest.mark.django_db
class UserProjectAssociationTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.project = Project.objects.create(name='Test Project')

    def test_associate_user_with_project(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.post(reverse('associate_user_project'), {'project_id': self.project.id})
        assert response.status_code == status.HTTP_200_OK

    def test_associate_user_with_nonexistent_project(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.post(reverse('associate_user_project'), {'project_id': 999})
        assert response.status_code == status.HTTP_404_NOT_FOUND

@pytest.mark.django_db
class CurrencyViewSetTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.currency = Currency.objects.create(code='USD')

    def test_list_currency_codes_authorized(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('currency-list'))
        assert response.status_code == status.HTTP_200_OK
        assert response.data == [{'code': 'USD'}]

    def test_list_currency_codes_unauthorized(self):
        response = self.client.get(reverse('currency-list'))
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_partial_update_currency_code(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.patch(reverse('currency-detail', args=[self.currency.id]), {'code': 'EUR'})
        assert response.status_code == status.HTTP_200_OK
        self.currency.refresh_from_db()
        assert self.currency.code == 'EUR'

@pytest.mark.django_db
class BudgetStatisticsTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.budget = Budget.objects.create(amount=1000)

    def test_budget_submission(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.post(reverse('budget-submit'), {'amount': 1500})
        assert response.status_code == status.HTTP_201_CREATED

    def test_get_budget_statistics(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('budget-statistics'))
        assert response.status_code == status.HTTP_200_OK

@pytest.mark.django_db
class ProjectManagementTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.project = Project.objects.create(name='Active Project', is_active=True)

    def test_active_projects(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('active-projects'))
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) > 0

    def test_archived_clients(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('archived-clients'))
        assert response.status_code == status.HTTP_200_OK

@pytest.mark.django_db
class TaskViewSetTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.task = Task.objects.create(name='Test Task')

    def test_get_task_501(self):
        response = self.client.get(reverse('task-list'))
        assert response.status_code == status.HTTP_501_NOT_IMPLEMENTED

    def test_delete_task_501(self):
        response = self.client.delete(reverse('task-detail', args=[self.task.id]))
        assert response.status_code == status.HTTP_501_NOT_IMPLEMENTED

    def test_put_task_invalid_id(self):
        response = self.client.put(reverse('task-detail', args=[999]), {'name': 'Updated Task'})
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_post_create_task(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.post(reverse('task-list'), {'name': 'New Task'})
        assert response.status_code == status.HTTP_201_CREATED

@pytest.mark.django_db
class TimeEntriesRetrievalTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.time_entry = TimeEntry.objects.create(date='2023-01-01', hours=8)

    def test_daily_summary_valid_date(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('time-summary', args=['2023-01-01']))
        assert response.status_code == status.HTTP_200_OK

    def test_daily_summary_invalid_date(self):
        response = self.client.get(reverse('time-summary', args=['invalid-date']))
        assert response.status_code == status.HTTP_400_BAD_REQUEST

@pytest.mark.django_db
class ReportsViewTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')

    def test_reports_authorized_access(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('reports'))
        assert response.status_code == status.HTTP_200_OK

    def test_reports_unauthorized_access(self):
        response = self.client.get(reverse('reports'))
        assert response.status_code == status.HTTP_403_FORBIDDEN

@pytest.mark.django_db
class ClientsEndpointTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')

    def test_valid_api_key_access(self):
        response = self.client.get(reverse('clients'), HTTP_AUTHORIZATION='ApiKey valid_api_key')
        assert response.status_code == status.HTTP_200_OK

    def test_invalid_api_key_access(self):
        response = self.client.get(reverse('clients'), HTTP_AUTHORIZATION='ApiKey invalid_api_key')
        assert response.status_code == status.HTTP_403_FORBIDDEN

@pytest.mark.django_db
class BitauthUserDataViewTests:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass', is_editor=True)

    def test_valid_api_key_and_editor_role(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.get(reverse('bitauth-user-data'))
        assert response.status_code == status.HTTP_200_OK

    def test_invalid_api_key(self):
        response = self.client.get(reverse('bitauth-user-data'), HTTP_AUTHORIZATION='ApiKey invalid_api_key')
        assert response.status_code == status.HTTP_403_FORBIDDEN

@pytest.mark.django_db
class JobSourceViewSetTests:
    def setup_method(self):
        self.client = APIClient()
        self.admin_user = User.objects.create_superuser(username='admin', password='adminpass')
        self.job_source = JobSource.objects.create(name='Test Job Source')

    def test_add_job_source_by_admin(self):
        self.client.login(username='admin', password='adminpass')
        response = self.client.post(reverse('jobsource-list'), {'name': 'New Job Source'})
        assert response.status_code == status.HTTP_201_CREATED

    def test_add_duplicate_job_source(self):
        self.client.login(username='admin', password='adminpass')
        response = self.client.post(reverse('jobsource-list'), {'name': 'Test Job Source'})
        assert response.status_code == status.HTTP_409_CONFLICT

    def test_delete_job_source_by_admin(self):
        self.client.login(username='admin', password='adminpass')
        response = self.client.delete(reverse('jobsource-detail', args=[self.job_source.id]))
        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_delete_nonexistent_job_source(self):
        self.client.login(username='admin', password='adminpass')
        response = self.client.delete(reverse('jobsource-detail', args=[999]))
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_non_admin_user_add_job_source(self):
        non_admin_user = User.objects.create_user(username='nonadmin', password='nonadminpass')
        self.client.login(username='nonadmin', password='nonadminpass')
        response = self.client.post(reverse('jobsource-list'), {'name': 'Unauthorized Job Source'})
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_non_admin_user_delete_job_source(self):
        non_admin_user = User.objects.create_user(username='nonadmin', password='nonadminpass')
        self.client.login(username='nonadmin', password='nonadminpass')
        response = self.client.delete(reverse('jobsource-detail', args=[self.job_source.id]))
        assert response.status_code == status.HTTP_403_FORBIDDEN