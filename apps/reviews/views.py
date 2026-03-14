from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.contracts.models import Contract
from .models import Review
from .forms import ReviewForm


@login_required
def review_create(request, contract_pk):
    contract = get_object_or_404(Contract, pk=contract_pk)

    if contract.client != request.user:
        messages.error(request, 'Faqat mijoz baho bera oladi.')
        return redirect('contracts:detail', pk=contract_pk)
    if contract.status != 'finished':
        messages.error(request, 'Faqat tugallangan contractga baho bering.')
        return redirect('contracts:detail', pk=contract_pk)
    if hasattr(contract, 'review'):
        messages.warning(request, 'Siz allaqachon baho bergansiz.')
        return redirect('contracts:detail', pk=contract_pk)

    form = ReviewForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        r          = form.save(commit=False)
        r.contract = contract
        r.save()
        messages.success(request, '⭐ Baho berildi! Rahmat.')
        return redirect('contracts:detail', pk=contract_pk)

    return render(request, 'reviews/form.html', {'form': form, 'contract': contract})
