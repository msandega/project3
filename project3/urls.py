from django.contrib import admin
from django.urls import path
from payments import views

urlpatterns = [
    path("admin/", admin.site.urls),

    # UI
    path("", views.home),
    path("pay/ui/", views.create_payment_ui),

    # API
    path("pay/", views.create_payment),
    path("pay/<uuid:payment_id>/confirm/", views.confirm_payment),
    path("pay/<uuid:payment_id>/", views.payment_status),
]
