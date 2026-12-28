from bisect import bisect_left, bisect_right

LIMITS = [500, 1000, 2000, 5000]  # Ngưỡng khối lượng (gam)
FEES = [22000, 27000, 33000, 45000, 60000]  # Mức cước (đồng)


def shipping_fee(weight):
    if weight <= 0:
        return f"Khối lượng không hợp lệ: {weight}"

    index = bisect_left(LIMITS, weight)

    return FEES[index]


if __name__ == "__main__":
    for weight in [350, 500, 501, 1000, 2000, 5000, 7200, 0, -50]:
        print(weight, "g ->", shipping_fee(weight))