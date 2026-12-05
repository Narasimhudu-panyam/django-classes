from decimal import Decimal, InvalidOperation

from django.db.models import F, Q, Sum
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.html import escape

from .forms import OrderForm
from .models import Dish, Order
from .service import ServiceForm


HOURS = {
    "Monday to Friday": "9:00 AM to 10:00 PM",
    "Saturday and Sunday": "7:00 AM to 11:00 PM",
}


def home(request):
    return render(request, "order/home.html")


def dish(request, dish_id):
    selected_dish = get_object_or_404(Dish, pk=dish_id, is_available=True)
    tags = [tag.strip() for tag in selected_dish.tags.split(",") if tag.strip()]
    return render(request, "order/dish.html", {"dish": selected_dish, "tags": tags})


def hello(request):
    name = escape(request.GET.get("name", "guest"))
    return HttpResponse(f"Hello, {name}! You sent a {request.method} request to {request.path}")


def menu_page(request):
    dishes = Dish.objects.filter(is_available=True)
    q = request.GET.get("q", "").strip()
    if q:
        dishes = dishes.filter(
            Q(name__icontains=q) | Q(tags__icontains=q) | Q(about__icontains=q)
        )

    veg = request.GET.get("veg")
    if veg:
        dishes = dishes.filter(veg=True)

    max_price = request.GET.get("max", "").strip()
    if max_price:
        try:
            price_limit = Decimal(max_price)
            if price_limit >= 0:
                dishes = dishes.filter(price__lte=price_limit)
        except InvalidOperation:
            max_price = ""

    sort = request.GET.get("sort", "price")
    if sort not in ("price", "-price", "name"):
        sort = "price"
    dishes = dishes.order_by(sort)

    return render(request, "order/menu.html", {
        "dishes": dishes,
        "q": q,
        "veg": veg,
        "max_price": max_price,
        "sort": sort,
    })


def hello_name(request, name):
    return render(request, "order/name.html", {"name": name})


def about(request):
    return render(request, "order/about.html", {"hours": HOURS})


def services(request):
    services_list = ["Dine-in", "Takeaway", "Home Delivery", "Catering"]
    form = ServiceForm(request.POST or None)
    submitted = form.is_bound and form.is_valid()
    customer_name = form.cleaned_data["customer_name"] if submitted else ""
    if submitted:
        form = ServiceForm()
    return render(request, "order/service.html", {
        "services": services_list,
        "form": form,
        "submitted": submitted,
        "customer_name": customer_name,
    })


def service(request):
    return services(request)


def bill(request, dish_id, qty):
    selected_dish = get_object_or_404(Dish, pk=dish_id, is_available=True)
    if qty < 1:
        raise Http404("Quantity must be at least one.")
    total = qty * selected_dish.price
    return render(request, "order/bill.html", {
        "dish": selected_dish,
        "qty": qty,
        "total": total,
    })


def shout(request, word):
    return HttpResponse(f"<h1>Shout</h1><p>{escape(word)}</p>")


def order_page(request):
    form = OrderForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        order = form.save()
        return redirect("receipt", order_id=order.pk)
    return render(request, "order/place_order.html", {"form": form})


def receipt(request, order_id):
    order = get_object_or_404(
        Order.objects.select_related("dish"),
        pk=order_id,
    )
    return render(request, "order/receipt.html", {"order": order})


def order_list(request):
    today = timezone.localdate()
    orders = (
        Order.objects.filter(created_at__date=today)
        .select_related("dish")
        .order_by("-created_at")
    )
    totals = orders.aggregate(
        plates=Sum("quantity"),
        money=Sum(F("quantity") * F("dish__price")),
    )
    totals["plates"] = totals["plates"] or 0
    totals["money"] = totals["money"] or Decimal("0.00")
    return render(request, "order/order_list.html", {"orders": orders, "totals": totals})
