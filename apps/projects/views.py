from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Project
from .forms import ProjectForm


def project_list(request):
    qs = Project.objects.filter(status='open').select_related('client')
    q = request.GET.get('q', '')
    min_budget = request.GET.get('min_budget', '')
    max_budget = request.GET.get('max_budget', '')
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if min_budget:
        qs = qs.filter(budget__gte=min_budget)
    if max_budget:
        qs = qs.filter(budget__lte=max_budget)
    paginator = Paginator(qs, 9)
    projects  = paginator.get_page(request.GET.get('page', 1))
    return render(request, 'projects/list.html', {
        'projects': projects, 'q': q, 'min_budget': min_budget, 'max_budget': max_budget,
    })


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    bids = project.bids.select_related('freelancer').order_by('-created_at')
    user_bid = None
    if request.user.is_authenticated and request.user.is_freelancer():
        user_bid = bids.filter(freelancer=request.user).first()
    return render(request, 'projects/detail.html', {'project': project, 'bids': bids, 'user_bid': user_bid})


@login_required
def project_create(request):
    if not request.user.is_client():
        messages.error(request, 'Faqat mijozlar loyiha yaratishi mumkin.')
        return redirect('projects:list')
    form = ProjectForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        p = form.save(commit=False)
        p.client = request.user
        p.status = 'open'
        p.save()
        messages.success(request, f'"{p.title}" loyihasi joylandi! 🚀')
        return redirect('projects:detail', pk=p.pk)
    return render(request, 'projects/form.html', {'form': form, 'action': 'create'})


@login_required
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.client != request.user:
        messages.error(request, 'Ruxsat yo\'q.')
        return redirect('projects:detail', pk=pk)
    form = ProjectForm(request.POST or None, instance=project)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Loyiha yangilandi!')
        return redirect('projects:detail', pk=pk)
    return render(request, 'projects/form.html', {'form': form, 'project': project, 'action': 'edit'})


@login_required
def project_cancel(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.client != request.user or project.status != 'open':
        messages.error(request, 'Ruxsat yo\'q.')
        return redirect('projects:detail', pk=pk)
    project.status = 'cancelled'
    project.save()
    messages.success(request, 'Loyiha bekor qilindi.')
    return redirect('projects:my_projects')


@login_required
def my_projects(request):
    if request.user.is_client():
        projects = Project.objects.filter(client=request.user).order_by('-created_at')
        return render(request, 'projects/my_projects.html', {'projects': projects})
    else:
        from apps.bids.models import Bid
        bids = Bid.objects.filter(freelancer=request.user).select_related('project').order_by('-created_at')
        return render(request, 'projects/my_bids.html', {'bids': bids})
