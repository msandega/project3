from django.test import TestCase

# Create your tests here.
import pytest
from django.test import Client
from payments.models import Payment

@pytest.mark.django_db
def test_create_payment_api():
    client = Client()
    response = client.post(
        "/pay/",
        data={"amount": "100.00", "currency": "USD"},
        content_type="application/json"
    )
    assert response.status_code == 201
    assert "payment_id" in response.json()

@pytest.mark.django_db
def test_confirm_payment_api():
    payment = Payment.objects.create(amount=50, currency="EUR")
    client = Client()
    response = client.post(
        f"/pay/{payment.id}/confirm/",
        content_type="application/json"
    )
    assert response.status_code == 200
    assert response.json()["status"] == "SUCCESS"
