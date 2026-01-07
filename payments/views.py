from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Payment
from django.http import JsonResponse

# UI home page
def home(request):
    return render(request, "payments/home.html")

# UI payment handler
def create_payment_ui(request):
    if request.method == "POST":
        amount = request.POST.get("amount")
        currency = request.POST.get("currency")

        payment = Payment.objects.create(
            amount=amount,
            currency=currency
        )

        return render(request, "payments/result_page.html", {"payment": payment})

    return JsonResponse({"error": "Invalid request"}, status=400)

# API endpoints (unchanged)
@csrf_exempt
def create_payment(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    data = json.loads(request.body)
    payment = Payment.objects.create(
        amount=data["amount"],
        currency=data["currency"]
    )
    return JsonResponse({"payment_id": str(payment.id)}, status=201)

@csrf_exempt
def confirm_payment(request, payment_id):
    try:
        payment = Payment.objects.get(id=payment_id)
    except Payment.DoesNotExist:
        return JsonResponse({"error": "Payment not found"}, status=404)

    payment.status = "SUCCESS"
    payment.save()

    # If UI request, redirect back to result page
    if request.content_type != "application/json":
        return render(request, "payments/result_page.html", {"payment": payment})

    return JsonResponse({"id": str(payment.id), "status": payment.status})

def payment_status(request, payment_id):
    try:
        payment = Payment.objects.get(id=payment_id)
    except Payment.DoesNotExist:
        return JsonResponse({"error": "Payment not found"}, status=404)

    return JsonResponse({
        "id": str(payment.id),
        "amount": str(payment.amount),
        "currency": payment.currency,
        "status": payment.status
    })
