from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from trips.models import Trip
from .forms import SignUpForm, UserUpdateForm, UserProfileForm


class SignUpView(CreateView):
    """Register a new account and log the user in immediately."""

    form_class = SignUpForm
    template_name = 'accounts/signup.html'
    success_url = reverse_lazy('dashboard:index')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        messages.success(self.request, f'Welcome to Travel Planner, {self.object.username}! Your account is ready.')
        return response


class ProfileView(LoginRequiredMixin, TemplateView):
    """Display the logged-in user's profile summary and recent trips."""

    template_name = 'accounts/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = self.request.user.profile
        context['recent_trips'] = Trip.objects.filter(user=self.request.user).order_by('-start_date')[:5]
        context['trip_count'] = Trip.objects.filter(user=self.request.user).count()
        return context


@login_required
def edit_profile(request):
    """Combined form to edit both the User and UserProfile models at once."""
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated successfully.')
            return redirect('accounts:profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=request.user.profile)

    return render(request, 'accounts/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })
