import django_filters
from django import forms
from django_filters import CharFilter


from new_app.models import Task


# search company name
class TaskFilter(django_filters.FilterSet):
    title = CharFilter(label='',lookup_expr='icontains',widget=forms.TextInput
    (attrs={'placeholder':'Search Title','class':'form-control'}))
    class Meta:
        model = Task
        fields = ('title',)