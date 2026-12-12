from django.shortcuts import render, get_object_or_404,redirect
from .models import Opportunity, UserProfile
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import OpportunityForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q


def home(request):
    opportunities = Opportunity.objects.filter(is_verified=True)

    search_query = request.GET.get('q', '').strip()

    if search_query:
        opportunities = opportunities.filter(
            Q(title__icontains=search_query) |
            Q(organization__icontains=search_query) |
            Q(category__icontains=search_query) |
            Q(location__icontains=search_query)
        )

    opportunities = opportunities.order_by('-created_at')

    return render(
        request,
        'opportunities/home.html',
        {
            'opportunities': opportunities,
            'search_query': search_query
        }
    )

def opportunity_detail(request, opportunity_id):
        opportunity = get_object_or_404(
            Opportunity, 
            id=opportunity_id,
            is_verified=True
            )
        return render(
            request, 
            'opportunities/opportunity_detail.html', 
            {'opportunity': opportunity}
            )

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            account_type = request.POST.get('account_type')

            valid_types = [
                'student',
                'graduate',
                'job_seeker',
                'professional',
                'employer'
            ]

            if account_type not in valid_types:
                return render(
                    request,
                    'opportunities/register.html',
                    {
                        'form': form,
                        'error': 'Please select a valid account type.'
                    }
                )

            user = form.save()

            UserProfile.objects.create(
                user=user,
                account_type=account_type
            )

            login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(
        request,
        'opportunities/register.html',
        {'form': form}
    )

@login_required
def add_opportunity(request):
    if not request.user.is_staff:
        try:
            profile = UserProfile.objects.get(user=request.user)
        except UserProfile.DoesNotExist:
            messages.error(request, "Complete your profile first.")
            return redirect('home')

        if profile.account_type != 'employer':
            messages.error(request, "Only employers can submit opportunities.")
            return redirect('home')

    if request.method == 'POST':
        form = OpportunityForm(request.POST)
        if form.is_valid():
            opportunity = form.save(commit=False)
            opportunity.is_verified = False
            opportunity.save()
            messages.success(request, "Opportunity submitted for verification.")
            return redirect('home')
    else:
        form = OpportunityForm()

    return render(request, 'opportunities/add_opportunity.html', {'form': form})