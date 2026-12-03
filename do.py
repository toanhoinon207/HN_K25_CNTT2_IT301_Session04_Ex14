import timeit
import platform
import sys

from ma_xac_thuc import otp_value_v1, otp_value_v2

print("Python:", sys.version)
print("Máy đo:", platform.platform())

counters = [100, 200, 400, 800, 1000000, 1000000000]

print("\nKẾT QUẢ ĐO THỜI GIAN")

for counter in counters:
    print("\nCounter:", counter)

    if counter <= 800:
        time_v1 = timeit.timeit(
            lambda: otp_value_v1(7, counter, 1000000),
            number=1
        )
        print("GP1:", time_v1, "giây")
        print("Số lời gọi GP1:", counter + 1)

    time_v2 = timeit.timeit(
        lambda: otp_value_v2(7, counter, 1000000),
        number=1000
    ) / 1000

    print("GP2:", time_v2, "giây")
    print("Số lời gọi GP2: 1")
    print("Số vòng lặp GP2:", counter.bit_length())