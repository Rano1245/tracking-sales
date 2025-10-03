from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
import json
from .models import SalesLocation, TargetLocation
from django.contrib.auth.models import User
from django.shortcuts import render
from django.contrib.auth.decorators import login_required


# Sales update posisi
@csrf_exempt
def update_location(request):
    if request.method == "POST":
        data = json.loads(request.body)
        sales_id = data.get("sales_id")
        lat = data.get("latitude")
        lng = data.get("longitude")

        try:
            user = User.objects.get(id=sales_id)
            SalesLocation.objects.create(
                sales=user,
                latitude=float(lat),
                longitude=float(lng),
                timestamp=timezone.now()
            )
            return JsonResponse({"status": "success"})
        except User.DoesNotExist:
            return JsonResponse({"status": "failed", "error": "User not found"})
    return JsonResponse({"status": "failed"})


# Halaman map untuk sales
def show_map(request):
    targets = TargetLocation.objects.all()
    return render(request, "map.html", {"targets": targets})


# API lokasi sales terbaru
def get_sales_locations(request):
    latest_locations = {}
    for loc in SalesLocation.objects.order_by('sales_id', '-timestamp'):
        if loc.sales_id not in latest_locations:
            latest_locations[loc.sales_id] = {
                "id": loc.sales.id,
                "name": loc.sales.username,
                "latitude": float(loc.latitude),
                "longitude": float(loc.longitude),
                "timestamp": loc.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            }
    return JsonResponse(list(latest_locations.values()), safe=False)


# Dashboard admin
def dashboard_admin(request):
    return render(request, "dashboard_admin.html")


# API untuk tambah target
@csrf_exempt
@login_required
def add_target_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        name = data.get("name")
        lat = float(data.get("latitude"))
        lng = float(data.get("longitude"))
        desc = data.get("description", "")

        target = TargetLocation.objects.create(
            name=name,
            latitude=lat,
            longitude=lng,
            description=desc,
            created_by=request.user
        )
        return JsonResponse({"status": "success", "id": target.id})
    return JsonResponse({"status": "failed"})


# API ambil semua target
def get_targets(request):
    targets = TargetLocation.objects.all()
    data = [
        {
            "id": t.id,
            "name": t.name,
            "latitude": float(t.latitude),
            "longitude": float(t.longitude),
            "description": t.description or ""
        }
        for t in targets
    ]
    return JsonResponse(data, safe=False)


# API hapus target
@csrf_exempt
@login_required
def delete_target_api(request, target_id):
    try:
        target = TargetLocation.objects.get(id=target_id)
        target.delete()
        return JsonResponse({"status": "success"})
    except TargetLocation.DoesNotExist:
        return JsonResponse({"status": "failed", "error": "Target not found"})
    
def get_sales_history(request, sales_id):
    history = SalesLocation.objects.filter(sales_id=sales_id).order_by("timestamp")
    data = [
        {
            "lat": float(h.latitude),
            "lng": float(h.longitude),
            "timestamp": h.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        }
        for h in history
    ]
    return JsonResponse(data, safe=False)
