def calculate_discount(price, user_type):
    if user_type == "premium":
        return price * 0.8
    elif user_type == "member":
        return price * 0.9
    return price


def apply_coupon(price, coupon_code):
    if coupon_code == "SAVE20":
        return price * 0.8
    elif coupon_code == "SAVE10":
        return price * 0.9
    return price
