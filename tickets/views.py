from django.views.generic import ListView

from .models import Project

class ProjectListView(ListView):
    """Show list of projects"""

    model = Project
    template_name = "project_list.html"