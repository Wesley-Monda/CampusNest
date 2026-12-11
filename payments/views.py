import json
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from reservations.models import Reservation
from .daraja import format_kenyan_phone, initiate_stk_push
from .models import Payment


@login_required
def initiate_payment(request, reservation_id):
    reservation = get_object_or_404(
        Reservation,
        pk=reservation_id,
        student=request.user,
    )
    amount = reservation.room.hostel.price_per_month

    if request.method == "POST":
        phone_number = request.POST.get("phone_number", "").strip()
        formatted_phone = format_kenyan_phone(phone_number)

        if len(formatted_phone) != 12 or not formatted_phone.startswith("254"):
            messages.error(request, "Please enter a valid Safaricom phone number (e.g. 0712345678).")
            return render(request, "payments/pay_reservation.html", {"reservation": reservation, "amount": amount})

        try:
            daraja_response = initiate_stk_push(
                phone_number=formatted_phone,
                amount=amount,
                account_reference=f"CN-{reservation.pk}",
                transaction_desc="Hostel Rent",
            )
        except Exception as exc:
            messages.error(request, f"Could not reach M-Pesa right now: {exc}")
            return render(request, "payments/pay_reservation.html", {"reservation": reservation, "amount": amount})

        if daraja_response.get("ResponseCode") == "0":
            Payment.objects.create(
                reservation=reservation,
                phone_number=formatted_phone,
                amount=amount,
                merchant_request_id=daraja_response.get("MerchantRequestID", ""),
                checkout_request_id=daraja_response["CheckoutRequestID"],
                result_desc=daraja_response.get("ResponseDescription", "STK Push sent"),
                status=Payment.Status.PENDING,
            )
            messages.success(
                request,
                "STK Push sent! Check your phone and enter your M-Pesa PIN to complete payment.",
            )
            return redirect("reservation_detail", pk=reservation.pk)

        messages.error(
            request,
            daraja_response.get("errorMessage", "M-Pesa request was declined. Please try again."),
        )

    return render(
        request,
        "payments/pay_reservation.html",
        {
            "reservation": reservation,
            "amount": amount,
        },
    )


@csrf_exempt
@require_POST
def mpesa_callback(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
        stk_callback = data["Body"]["stkCallback"]
        checkout_request_id = stk_callback["CheckoutRequestID"]
        result_code = stk_callback["ResultCode"]
        result_desc = stk_callback.get("ResultDesc", "")
    except (KeyError, ValueError, TypeError):
        return JsonResponse({"ResultCode": 1, "ResultDesc": "Invalid payload"}, status=400)

    payment = Payment.objects.filter(checkout_request_id=checkout_request_id).first()
    if not payment:
        return JsonResponse({"ResultCode": 0, "ResultDesc": "Accepted"})

    payment.result_desc = result_desc

    if result_code == 0:
        metadata_items = stk_callback.get("CallbackMetadata", {}).get("Item", [])
        receipt = ""
        for item in metadata_items:
            if item.get("Name") == "MpesaReceiptNumber":
                receipt = item.get("Value", "")
                break

        payment.mpesa_receipt_number = receipt
        payment.status = Payment.Status.COMPLETED
        payment.save()

        # Mark room occupied / reservation approved upon successful payment
        reservation = payment.reservation
        if reservation.status == "pending":
            reservation.status = "approved"
            reservation.save(update_fields=["status"])
        room = reservation.room
        if room.status != "occupied":
            room.status = "occupied"
            room.save(update_fields=["status"])
    else:
        payment.status = Payment.Status.FAILED
        payment.save()

    return JsonResponse({"ResultCode": 0, "ResultDesc": "Accepted"})

@login_required
def payment_status(request, reservation_id):
    reservation = get_object_or_404(
        Reservation,
        pk=reservation_id,
        student=request.user,
    )
    latest_payment = reservation.payments.first()  # ordered by -created_at
    if not latest_payment:
        return JsonResponse({"has_payment": False})

    return JsonResponse({
        "has_payment": True,
        "status": latest_payment.status,
        "mpesa_receipt_number": latest_payment.mpesa_receipt_number,
        "result_desc": latest_payment.result_desc,
        "reservation_status": reservation.status,
    })