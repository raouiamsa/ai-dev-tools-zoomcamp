from django.test import TestCase
from django.urls import reverse
from .models import Todo
from .forms import TodoForm


class TodoModelTests(TestCase):
    def test_create_todo_defaults(self):
        t = Todo.objects.create(title='Model Test')
        self.assertFalse(t.is_resolved)

    def test_str_representation(self):
        t = Todo.objects.create(title='Str Test')
        self.assertIn('Str Test', str(t))
        t.is_resolved = True
        t.save()
        self.assertIn('done', str(t).lower())


class TodoFormTests(TestCase):
    def test_form_valid_with_due_date(self):
        data = {'title': 'Form Test', 'description': 'desc', 'due_date': '2025-12-31'}
        form = TodoForm(data=data)
        self.assertTrue(form.is_valid())

    def test_form_invalid_without_title(self):
        data = {'title': '', 'description': 'no title'}
        form = TodoForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)


class TodoViewTests(TestCase):
    def test_list_view_status_code(self):
        resp = self.client.get(reverse('todo_app:todo_list'))
        self.assertEqual(resp.status_code, 200)

    def test_create_view_creates_todo(self):
        data = {'title': 'Create View', 'description': 'from test', 'due_date': '2025-12-31'}
        resp = self.client.post(reverse('todo_app:todo_create'), data)
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(Todo.objects.filter(title='Create View').exists())

    def test_update_view_updates_todo(self):
        t = Todo.objects.create(title='Old')
        data = {'title': 'Updated', 'description': 'updated'}
        resp = self.client.post(reverse('todo_app:todo_update', kwargs={'pk': t.pk}), data)
        self.assertEqual(resp.status_code, 302)
        t.refresh_from_db()
        self.assertEqual(t.title, 'Updated')

    def test_delete_view_deletes_todo(self):
        t = Todo.objects.create(title='To Delete')
        resp = self.client.post(reverse('todo_app:todo_delete', kwargs={'pk': t.pk}))
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Todo.objects.filter(pk=t.pk).exists())

    def test_toggle_resolved_toggles(self):
        t = Todo.objects.create(title='Toggle Test')
        resp = self.client.get(reverse('todo_app:todo_toggle', kwargs={'pk': t.pk}))
        self.assertEqual(resp.status_code, 302)
        t.refresh_from_db()
        self.assertTrue(t.is_resolved)

