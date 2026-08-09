from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .forms import RegisterForm, ProfileForm, HouseForm, HouseSearchForm, RentalRequestForm, ContactForm
from .models import Profile, House, Area, Favorite, RentalRequest, HouseImage


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(
                user=user,
                role=form.cleaned_data['role'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address'],
            )
            login(request, user)
            messages.success(request, 'Account created successfully. Welcome to GHARPATTI BAA!')
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'accounts/profile.html', {'form': form, 'profile': profile})


def home_view(request):
    featured_houses = House.objects.filter(status='available')[:4]
    popular_areas = Area.objects.all()[:6]
    user_favorite_ids = []
    if request.user.is_authenticated:
        user_favorite_ids = list(Favorite.objects.filter(user=request.user).values_list('house_id', flat=True))
    context = {
        'featured_houses': featured_houses,
        'popular_areas': popular_areas,
        'user_favorite_ids': user_favorite_ids,
    }
    return render(request, 'home.html', context)


def house_list_view(request):
    form = HouseSearchForm(request.GET or None)
    houses = House.objects.all()

    if form.is_valid():
        data = form.cleaned_data

        if data.get('q'):
            houses = houses.filter(
                Q(title__icontains=data['q']) |
                Q(address__icontains=data['q']) |
                Q(area__name__icontains=data['q'])
            )
        if data.get('area'):
            houses = houses.filter(area=data['area'])
        if data.get('min_price') is not None:
            houses = houses.filter(price__gte=data['min_price'])
        if data.get('max_price') is not None:
            houses = houses.filter(price__lte=data['max_price'])
        if data.get('house_type'):
            houses = houses.filter(house_type=data['house_type'])
        if data.get('bedrooms'):
            houses = houses.filter(bedrooms__gte=data['bedrooms'])
        if data.get('bathrooms'):
            houses = houses.filter(bathrooms__gte=data['bathrooms'])
        if data.get('furnished'):
            houses = houses.filter(furnished=True)
        if data.get('parking'):
            houses = houses.filter(parking=True)
        if data.get('pet_friendly'):
            houses = houses.filter(pet_friendly=True)

        if data.get('sort') == 'price_asc':
            houses = houses.order_by('price')
        elif data.get('sort') == 'price_desc':
            houses = houses.order_by('-price')
    else:
        houses = houses.filter(status='available')

    user_favorite_ids = []
    if request.user.is_authenticated:
        user_favorite_ids = list(Favorite.objects.filter(user=request.user).values_list('house_id', flat=True))

    context = {
        'houses': houses,
        'form': form,
        'user_favorite_ids': user_favorite_ids,
    }
    return render(request, 'houses/house_list.html', context)


def house_detail_view(request, pk):
    house = get_object_or_404(House, pk=pk)
    is_owner = request.user.is_authenticated and request.user == house.owner
    is_favorited = request.user.is_authenticated and Favorite.objects.filter(user=request.user, house=house).exists()
    similar_houses = House.objects.filter(area=house.area, status='available').exclude(pk=house.pk)[:4]

    user_favorite_ids = []
    if request.user.is_authenticated:
        user_favorite_ids = list(Favorite.objects.filter(user=request.user).values_list('house_id', flat=True))

    context = {
        'house': house,
        'is_owner': is_owner,
        'is_favorited': is_favorited,
        'similar_houses': similar_houses,
        'user_favorite_ids': user_favorite_ids,
    }
    return render(request, 'houses/house_detail.html', context)


def _is_owner_role(user):
    return hasattr(user, 'profile') and user.profile.role == 'owner'


@login_required
def add_house_view(request):
    if not _is_owner_role(request.user):
        messages.error(request, 'Only owners can add houses.')
        return redirect('home')

    if request.method == 'POST':
        form = HouseForm(request.POST, request.FILES)
        if form.is_valid():
            house = form.save(commit=False)
            house.owner = request.user
            house.save()
            messages.success(request, 'House added successfully.')
            return redirect('house_detail', pk=house.pk)
    else:
        form = HouseForm()

    return render(request, 'houses/add_house.html', {'form': form})


@login_required
def edit_house_view(request, pk):
    house = get_object_or_404(House, pk=pk)
    if house.owner != request.user:
        messages.error(request, 'You are not authorized to edit this house.')
        return redirect('house_detail', pk=house.pk)

    if request.method == 'POST':
        form = HouseForm(request.POST, request.FILES, instance=house)
        if form.is_valid():
            form.save()
            messages.success(request, 'House updated successfully.')
            return redirect('house_detail', pk=house.pk)
    else:
        form = HouseForm(instance=house)

    return render(request, 'houses/edit_house.html', {'form': form, 'house': house})


@login_required
def delete_house_view(request, pk):
    house = get_object_or_404(House, pk=pk)
    if house.owner != request.user:
        messages.error(request, 'You are not authorized to delete this house.')
        return redirect('house_detail', pk=house.pk)

    if request.method == 'POST':
        house.delete()
        messages.success(request, 'House deleted successfully.')
        return redirect('my_houses')

    return render(request, 'houses/house_confirm_delete.html', {'house': house})


@login_required
def my_houses_view(request):
    houses = House.objects.filter(owner=request.user)
    return render(request, 'houses/my_houses.html', {'houses': houses})


@login_required
def toggle_favorite_view(request, pk):
    house = get_object_or_404(House, pk=pk)
    favorite, created = Favorite.objects.get_or_create(user=request.user, house=house)

    if not created:
        favorite.delete()
        messages.success(request, 'Removed from favorites.')
    else:
        messages.success(request, 'Added to favorites.')

    next_url = request.POST.get('next') or request.GET.get('next')
    if next_url:
        return redirect(next_url)
    return redirect('house_detail', pk=house.pk)


@login_required
def favorites_view(request):
    favorites = Favorite.objects.filter(user=request.user).select_related('house')
    user_favorite_ids = list(favorites.values_list('house_id', flat=True))
    context = {
        'favorites': favorites,
        'user_favorite_ids': user_favorite_ids,
    }
    return render(request, 'favorites/favorites.html', context)

@login_required
def send_rental_request_view(request, pk):
    house = get_object_or_404(House, pk=pk)

    if house.owner == request.user:
        messages.error(request, 'You cannot request your own house.')
        return redirect('house_detail', pk=house.pk)

    if house.status != 'available':
        messages.error(request, 'This house is not currently available for rent.')
        return redirect('house_detail', pk=house.pk)

    existing = RentalRequest.objects.filter(tenant=request.user, house=house, status='pending').exists()
    if existing:
        messages.error(request, 'You already have a pending request for this house.')
        return redirect('house_detail', pk=house.pk)

    if request.method == 'POST':
        form = RentalRequestForm(request.POST)
        if form.is_valid():
            rental_request = form.save(commit=False)
            rental_request.tenant = request.user
            rental_request.house = house
            rental_request.save()
            messages.success(request, 'Rental request submitted.')
            return redirect('my_requests')
    else:
        form = RentalRequestForm()

    return render(request, 'requests/send_request.html', {'form': form, 'house': house})


@login_required
def my_requests_view(request):
    requests_qs = RentalRequest.objects.filter(tenant=request.user).select_related('house')
    return render(request, 'requests/my_requests.html', {'requests': requests_qs})


@login_required
def cancel_request_view(request, pk):
    rental_request = get_object_or_404(RentalRequest, pk=pk)

    if rental_request.tenant != request.user:
        messages.error(request, 'You are not authorized to cancel this request.')
        return redirect('my_requests')

    if rental_request.status != 'pending':
        messages.error(request, 'Only pending requests can be cancelled.')
        return redirect('my_requests')

    if request.method == 'POST':
        rental_request.status = 'cancelled'
        rental_request.save()
        messages.success(request, 'Rental request cancelled.')

    return redirect('my_requests')


@login_required
def received_requests_view(request):
    if not _is_owner_role(request.user):
        messages.error(request, 'Only owners can view received requests.')
        return redirect('home')

    requests_qs = RentalRequest.objects.filter(house__owner=request.user).select_related('house', 'tenant')
    return render(request, 'requests/received_requests.html', {'requests': requests_qs})


@login_required
def approve_request_view(request, pk):
    rental_request = get_object_or_404(RentalRequest, pk=pk)

    if rental_request.house.owner != request.user:
        messages.error(request, 'You are not authorized to approve this request.')
        return redirect('received_requests')

    if rental_request.status != 'pending':
        messages.error(request, 'This request has already been processed.')
        return redirect('received_requests')

    if request.method == 'POST':
        rental_request.status = 'approved'
        rental_request.save()

        rental_request.house.status = 'rented'
        rental_request.house.save()

        RentalRequest.objects.filter(
            house=rental_request.house, status='pending'
        ).exclude(pk=rental_request.pk).update(status='rejected')

        messages.success(request, 'Rental request approved.')

    return redirect('received_requests')


@login_required
def reject_request_view(request, pk):
    rental_request = get_object_or_404(RentalRequest, pk=pk)

    if rental_request.house.owner != request.user:
        messages.error(request, 'You are not authorized to reject this request.')
        return redirect('received_requests')

    if rental_request.status != 'pending':
        messages.error(request, 'This request has already been processed.')
        return redirect('received_requests')

    if request.method == 'POST':
        rental_request.status = 'rejected'
        rental_request.save()
        messages.success(request, 'Rental request rejected.')

    return redirect('received_requests')

@login_required
def dashboard_view(request):
    if _is_owner_role(request.user):
        houses = House.objects.filter(owner=request.user)
        requests_qs = RentalRequest.objects.filter(house__owner=request.user)
        context = {
            'role': 'owner',
            'total_houses': houses.count(),
            'available_houses': houses.filter(status='available').count(),
            'rented_houses': houses.filter(status='rented').count(),
            'pending_requests': requests_qs.filter(status='pending').count(),
            'approved_requests': requests_qs.filter(status='approved').count(),
            'recent_houses': houses.order_by('-created_at')[:4],
            'recent_requests': requests_qs.select_related('house', 'tenant').order_by('-created_at')[:5],
        }
    else:
        favorites = Favorite.objects.filter(user=request.user)
        requests_qs = RentalRequest.objects.filter(tenant=request.user)
        context = {
            'role': 'tenant',
            'favorite_count': favorites.count(),
            'pending_requests': requests_qs.filter(status='pending').count(),
            'approved_requests': requests_qs.filter(status='approved').count(),
            'rejected_requests': requests_qs.filter(status='rejected').count(),
            'recent_favorites': favorites.select_related('house')[:4],
            'recent_requests': requests_qs.select_related('house').order_by('-created_at')[:5],
        }
    return render(request, 'accounts/dashboard.html', context)

def about_view(request):
    stats = {
        'total_houses': House.objects.count(),
        'total_areas': Area.objects.count(),
        'total_owners': Profile.objects.filter(role='owner').count(),
        'total_tenants': Profile.objects.filter(role='tenant').count(),
    }
    return render(request, 'about.html', stats)


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thanks for reaching out! We will get back to you soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})