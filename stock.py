import os
from datetime import datetime, timedelta

from models import Order, Product

# how long an unpaid order may hold stock
RESERVATION_MINUTES = int(os.getenv("RESERVATION_MINUTES", "30"))


def release_reservation(session, order, payment_status):
    """Give back the stock held by an unpaid order. Safe to call twice."""
    # only "Pending" orders hold stock
    if order.payment_status != "Pending":
        return

    for item in order.items:
        product = session.query(Product).filter(Product.id == item.product_id).with_for_update().first()
        if product:
            product.reserved_stock = max(product.reserved_stock - item.quantity, 0)

    order.payment_status = payment_status


def expire_old_reservations(session):
    cutoff = datetime.now() - timedelta(minutes=RESERVATION_MINUTES)
    stale = (
        session.query(Order)
        .filter(Order.payment_status == "Pending", Order.status == "Pending", Order.created_at < cutoff)
        .with_for_update(skip_locked=True)
        .all()
    )
    for order in stale:
        release_reservation(session, order, "Expired")
        order.status = "Cancelled"
    session.commit()
