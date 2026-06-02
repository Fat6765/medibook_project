from django.shortcuts import render
from .models import Notification

def liste_notifications(request):
    notifications = Notification.objects.select_related(
        "rendez_vous", "rendez_vous__patient", "rendez_vous__medecin"
    ).order_by("-envoye_le")
    total_notifications = notifications.count()
    success_notifications = notifications.filter(statut_succes=True).count()
    return render(
        request,
        "liste.html",
        {
            "notifications": notifications,
            "total_notifications": total_notifications,
            "success_notifications": success_notifications,
        },
    )
