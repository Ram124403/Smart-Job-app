from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm, ApplicationForm
from .models import Job, Profile, Application
from .services import search_jobs_from_adzuna

def home_view(request):
    jobs = Job.objects.all().order_by('-posted_at')[:5]   
    
    # Fetch users job applications if logged in
    applications = []
    if request.user.is_authenticated:
        applications = Application.objects.filter(user=request.user).select_related('job').order_by('-applied_at')
    
    return render(request, 'home.html', {'latest_jobs': jobs, 'applications': applications})


def about_view(request):
    return render(request, 'about.html')


def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            messages.success(request, 'Account created! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def profile(request):
    # 🔹 create profile with safe defaults if it doesn't exist
    profile_obj, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={
            'full_name': '',
            'skills': '',
            'bio': '',
            'work_experience': '',
            'education': '',
        },
    )

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile_obj,
        )

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('profile')

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile_obj)

    context = {
        'u_form': u_form,
        'p_form': p_form,
        'profile': profile_obj,
    }
    return render(request, 'profile.html', context)

def api_job_list(request):
    """
    Show real jobs from Adzuna with search by keyword + location.
    """
    query = request.GET.get("q", "")           # job title/keywords
    location = request.GET.get("loc", "")      # city / state

    # Some default values when page first loads
    if not query and not location:
        query = "software developer"
        location = "Hyderabad"

    jobs = []
    error = None

    try:
        jobs = search_jobs_from_adzuna(query=query, location=location, page=1, results_per_page=20)
    except Exception as e:
        error = str(e)

    context = {
        "jobs": jobs,
        "query": query,
        "location": location,
        "error": error,
    }
    return render(request, "jobs/api_job_list.html", context)


def home(request):
    """
    Home page with latest jobs on left side.
    """
    latest_jobs = Job.objects.order_by('-posted_at')[:5]
    return render(request, 'home.html', {'latest_jobs': latest_jobs})


def job_list(request):
    """
    Page that shows all jobs from our own Job model.
    """
    jobs = Job.objects.order_by('-posted_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})


def job_detail(request, pk):
    """
    Show full details for one job.
    """
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})


@login_required
def apply_job(request, pk):
    """
    Apply for a job with a detailed form.
    """
    job = get_object_or_404(Job, pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.user = request.user
            application.save()
            return redirect('job_detail', pk=pk)
    else:
        # pre-fill with user info if available
        initial = {
            'full_name': request.user.get_full_name() or request.user.username,
            'email': request.user.email,
        }
        form = ApplicationForm(initial=initial)

    return render(request, 'jobs/apply_job.html', {'job': job, 'form': form})