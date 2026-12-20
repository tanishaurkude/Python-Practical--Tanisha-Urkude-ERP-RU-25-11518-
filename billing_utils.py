# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 2 - Collections, Modules & Functions
# Question: 2.1 - helper module (billing_utils.py)
import math

GST_RATE = 0.18


def line_total(item):
    return item["price"] * item["qty"]


def cart_subtotal(cart):
    return sum(line_total(i) for i in cart)


def tiered_discount_rate(subtotal):
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def promo_discount(cart, promo_categories, rate=0.05):
    return sum(line_total(i) * rate for i in cart if i["category"] in promo_categories)


def gst_amount(amount):
    return amount * GST_RATE


def round_up_rupee(amount):
    return math.ceil(amount)
