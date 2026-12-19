"""送料は円単位で計算する。"""


class InvalidOrder(ValueError):
    """注文情報が入力条件を満たしていない。"""


def quote(order: object) -> dict[str, int]:
    if not isinstance(order, dict):
        raise InvalidOrder("invalid_order")
    subtotal = order.get("subtotal_yen")
    if type(subtotal) is not int or subtotal < 0:
        raise InvalidOrder("invalid_subtotal")
    region = order.get("region")
    if region not in ("standard", "remote"):
        raise InvalidOrder("invalid_region")

    if region == "remote":
        shipping = 1200
    elif subtotal >= 5000:
        shipping = 0
    else:
        shipping = 600
    return {"shipping_yen": shipping, "total_yen": subtotal + shipping}
