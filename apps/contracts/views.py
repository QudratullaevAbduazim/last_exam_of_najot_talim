from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Contract


@login_required
def my_contracts(request):
    if request.user.is_client():
        contracts = Contract.objects.filter(client=request.user).select_related('project', 'freelancer').order_by('-created_at')
    else:
        contracts = Contract.objects.filter(freelancer=request.user).select_related('project', 'client').order_by('-created_at')
    return render(request, 'contracts/list.html', {'contracts': contracts})


@login_required
def contract_detail(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    if request.user not in [contract.client, contract.freelancer]:
        messages.error(request, "Ruxsat yo'q.")
        return redirect('contracts:my_contracts')
    has_review = hasattr(contract, 'review')
    return render(request, 'contracts/detail.html', {'contract': contract, 'has_review': has_review})


@login_required
def contract_deliver(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    if contract.freelancer != request.user:
        messages.error(request, 'Faqat freelancer topshira oladi.')
        return redirect('contracts:detail', pk=pk)
    if contract.status != 'active':
        messages.error(request, 'Contract faol emas.')
        return redirect('contracts:detail', pk=pk)

    if request.method == 'POST':
        note = request.POST.get('delivery_note', '').strip()
        contract.status        = 'delivered'
        contract.delivered_at  = timezone.now()
        contract.delivery_note = note
        contract.save()
        messages.success(request, '📦 Ish topshirildi! Mijoz tekshirib qabul qiladi.')
        return redirect('contracts:detail', pk=pk)

    return render(request, 'contracts/deliver.html', {'contract': contract})


@login_required
def contract_accept_delivery(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    if contract.client != request.user:
        messages.error(request, 'Faqat mijoz qabul qila oladi.')
        return redirect('contracts:detail', pk=pk)
    if contract.status != 'delivered':
        messages.error(request, 'Hali ish topshirilmagan.')
        return redirect('contracts:detail', pk=pk)

    contract.status  = 'finished'
    contract.finished_at = timezone.now()
    contract.save()
    contract.project.status = 'completed'
    contract.project.save()

    messages.success(request, '✅ Ish qabul qilindi! Endi baho bering.')
    return redirect('reviews:create', contract_pk=pk)


@login_required
def contract_reject_delivery(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    if contract.client != request.user:
        messages.error(request, 'Faqat mijoz rad eta oladi.')
        return redirect('contracts:detail', pk=pk)
    if contract.status != 'delivered':
        messages.error(request, 'Hali ish topshirilmagan.')
        return redirect('contracts:detail', pk=pk)

    contract.status  = 'active'
    contract.delivered_at = None
    contract.delivery_note = ''
    contract.save()
    messages.warning(request, '🔄 Ish qaytarildi. Freelancer qayta ishlaydi.')
    return redirect('contracts:detail', pk=pk)


@login_required
def contract_finish(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    if contract.client != request.user:
        messages.error(request, 'Faqat mijoz tugatishi mumkin.')
        return redirect('contracts:detail', pk=pk)
    if contract.status not in ('active', 'delivered'):
        messages.error(request, 'Contract allaqachon yopilgan.')
        return redirect('contracts:detail', pk=pk)

    contract.status = 'finished'
    contract.finished_at = timezone.now()
    contract.save()
    contract.project.status = 'completed'
    contract.project.save()

    messages.success(request, '✅ Loyiha tugallandi! Endi baho bering.')
    return redirect('reviews:create', contract_pk=pk)
