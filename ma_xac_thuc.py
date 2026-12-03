"""Sinh mã xác thực theo bộ đếm cho thiết bị thanh toán MoMo tại cửa hàng (mô hình đơn giản hóa)."""

def otp_value_v1(seed, counter, mod):
    if counter == 0:
        return 1 % mod

    result = otp_value_v1(seed, counter - 1, mod)

    return (result * seed) % mod

def otp_value_v2(seed, counter, mod):
    result = 1 % mod
    base = seed % mod

    while counter > 0:
        if counter % 2 == 1:
            result = (result * base) % mod

        base = (base * base) % mod

        counter = counter // 2

    return result


def otp_message(seed, counter, mod):
    if counter < 0:
        return "Bộ đếm không hợp lệ."

    if mod < 1 or mod > 1000000:
        return "Cấu hình thiết bị không hợp lệ."

    result = otp_value_v2(seed, counter, mod)

    return f"Mã xác thực lần {counter}: {result:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(123457, 10, 999983))
    print(otp_message(123457, 0, 999983))
    print(otp_message(5, 4, 1))
    print(otp_message(123457, -1, 999983))
    print(otp_message(123457, 5000, 999983))
    print(otp_message(123457, 1000000000, 999983))