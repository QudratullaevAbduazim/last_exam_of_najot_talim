from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.projects.models import Project
from apps.contracts.models import Contract
from .models import Bid
from .forms import BidForm


@login_required
def bid_create(request, project_pk):
    project = get_object_or_404(Project, pk=project_pk)

    if not request.user.is_freelancer():
        messages.error(request, 'Faqat freelancerlar taklif yuborishi mumkin.')
        return redirect('projects:detail', pk=project_pk)
    if project.status != 'open':
        messages.error(request, 'Bu loyiha ochiq emas.')
        return redirect('projects:detail', pk=project_pk)
    if project.client == request.user:
        messages.error(request, "O'z loyihangizga taklif yubora olmaysiz.")
        return redirect('projects:detail', pk=project_pk)
    if Bid.objects.filter(project=project, freelancer=request.user).exists():
        messages.warning(request, 'Siz bu loyihaga allaqachon taklif yuborgansiz.')
        return redirect('projects:detail', pk=project_pk)

    form = BidForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        bid = form.save(commit=False)
        bid.project    = project
        bid.freelancer = request.user
        bid.status     = 'pending'
        bid.save()
        messages.success(request, 'Taklifingiz yuborildi! 📨')
        return redirect('projects:detail', pk=project_pk)

    return render(request, 'projects/bid_form.html', {'form': form, 'project': project})


@login_required
def bid_accept(request, bid_pk):
    bid     = get_object_or_404(Bid, pk=bid_pk)
    project = bid.project

    if project.client != request.user:
        messages.error(request, 'Ruxsat yo\'q.')
        return redirect('projects:detail', pk=project.pk)
    if project.status != 'open':
        messages.error(request, 'Loyiha allaqachon yopilgan.')
        return redirect('projects:detail', pk=project.pk)

    project.bids.all().update(status='rejected')
    bid.status = 'accepted'
    bid.save()
    project.status = 'in_progress'
    project.save()
    Contract.objects.create(
        project = project,
        client = request.user,
        freelancer = bid.freelancer,
        agreed_price = bid.price,
        status = 'active',
    )
    messages.success(request, f'🎉 {bid.freelancer.username} tanlandi! Contract yaratildi.')
    return redirect('contracts:my_contracts')


@login_required
def bid_delete(request, bid_pk):
    bid = get_object_or_404(Bid, pk=bid_pk)
    if bid.freelancer != request.user or bid.status != 'pending':
        messages.error(request, "Ruxsat yo'q.")
        return redirect('projects:detail', pk=bid.project.pk)
    project_pk = bid.project.pk
    bid.delete()
    messages.success(request, 'Taklif o\'chirildi.')
    return redirect('projects:detail', pk=project_pk)
