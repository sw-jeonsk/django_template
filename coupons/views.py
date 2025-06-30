from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from .models import Coupon

def coupon_list(request):
    """
    Display a list of all coupons
    """
    coupons = Coupon.objects.filter(active=True)

    context = {
        'coupons': coupons,
    }

    return render(request, 'coupons/coupon_list.html', context)

def coupon_detail(request, coupon_id):
    """
    Display details of a specific coupon
    """
    coupon = get_object_or_404(Coupon, id=coupon_id)

    context = {
        'coupon': coupon,
    }

    return render(request, 'coupons/coupon_detail.html', context)

def apply_coupon(request):
    """
    Apply a coupon to the current session
    """
    if request.method == 'POST':
        code = request.POST.get('code')

        try:
            coupon = Coupon.objects.get(
                code__iexact=code,
                active=True,
                valid_from__lte=timezone.now(),
                valid_to__gte=timezone.now()
            )

            # Store coupon in session
            request.session['coupon_id'] = coupon.id
            messages.success(request, 'Coupon applied successfully!')

        except Coupon.DoesNotExist:
            request.session['coupon_id'] = None
            messages.error(request, 'Invalid coupon code!')

        return redirect('coupons:apply_coupon')

    # Get current coupon from session
    coupon_id = request.session.get('coupon_id')
    coupon = None
    if coupon_id:
        try:
            coupon = Coupon.objects.get(id=coupon_id)
        except Coupon.DoesNotExist:
            request.session['coupon_id'] = None

    context = {
        'coupon': coupon,
    }

    return render(request, 'coupons/apply_coupon.html', context)

def remove_coupon(request):
    """
    Remove the coupon from the current session
    """
    request.session['coupon_id'] = None
    messages.success(request, 'Coupon removed successfully!')
    return redirect('coupons:apply_coupon')
