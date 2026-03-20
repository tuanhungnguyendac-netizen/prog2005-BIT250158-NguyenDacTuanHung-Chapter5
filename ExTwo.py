import matplotlib.pyplot as plt
import numpy as np

# Biểu đồ cột
xep_loai = ["Xuất sắc", "Giỏi", "Trung bình", "Yếu", "Kém"]
so_luong = [6, 10, 12, 4, 1]

plt.figure()
plt.bar(xep_loai, so_luong)
plt.title("Kết quả học tập của lớp")
plt.xlabel("Xếp loại")
plt.ylabel("Số lượng học sinh")
plt.show()

# Vẽ 2 hàm số trên cùng biểu đồ
x = np.linspace(-5, 5, 100)

plt.figure()
plt.plot(x, x**2, label="y = x^2")
plt.plot(x, x**3, label="y = x^3")
plt.title("Đồ thị hàm số")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()

# Biểu đồ tròn
san_pham = ["A", "B", "C", "D", "E"]
phan_tram = [30, 25, 15, 20, 10]

plt.figure()
plt.pie(phan_tram, labels=san_pham, autopct="%1.1f%%")
plt.title("Tỷ lệ doanh số sản phẩm")
plt.show()

# Biểu đồ cột ngang
thanh_pho = [
    "Los Angeles", "San Diego", "San Jose", "San Francisco",
    "Fresno", "Sacramento", "Long Beach", "Oakland",
    "Bakersfield", "Anaheim"
]

dien_tich = [1302, 964, 469, 121, 300, 259, 133, 202, 388, 131]

plt.figure()
plt.barh(thanh_pho, dien_tich)
plt.title("Top 10 thành phố lớn nhất California theo diện tích")
plt.xlabel("Diện tích (km2)")
plt.ylabel("Thành phố")
plt.show()