from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Enquiry

SERVICES = [
    "Video Editing", "Photo Editing", "Reels Editing",
    "Wedding Editing", "YouTube Editing",
]

def home(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        phone = request.POST.get("phone", "").strip()
        service = request.POST.get("service", "").strip()
        message = request.POST.get("message", "").strip()

        if name and phone and service:
            Enquiry.objects.create(name=name, phone=phone, service=service, message=message)
            messages.success(request, "Thank you! Your enquiry has been submitted.")
            return redirect("home")
        messages.error(request, "Please fill in your name, phone and service.")

    return render(request, "studio/home.html", {"services": SERVICES})
