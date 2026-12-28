# Phân tích lỗi: cước giao theo khối lượng

## 1. Bảng tra chín kiện

| Khối lượng (g) | bisect_right | bisect_left | Cước mã hiện tại | Cước đúng |
|---|---|---|---|---|
| 350 | 0 | 0 | 22000 | 22000 |
| 500 | 1 | 0 | 27000 | 22000 |
| 501 | 1 | 1 | 27000 | 27000 |
| 1000 | 2 | 1 | 33000 | 27000 |
| 2000 | 3 | 2 | 45000 | 33000 |
| 5000 | 4 | 3 | 60000 | 45000 |
| 7200 | 4 | 4 | 60000 | 60000 |
| 0 | 0 | 0 | 22000 | Khối lượng không hợp lệ: 0 |
| -50 | 0 | 0 | 22000 | Khối lượng không hợp lệ: -50 |

## 2. Vì sao kiện 500 g lên mức trên

bisect_right trả về vị trí sau phần tử bằng 500,
tức chỉ số 1 nên FEES[1] = 27000 thay vì FEES[0] = 22000.

## 3. Vì sao kiểm thử trước không lộ lỗi

350, 501 và 7200 đều không bằng ngưỡng nên
bisect_left và bisect_right trả về cùng chỉ số.

Kiểm thử trước chưa thử các giá trị đúng bằng ngưỡng,
khối lượng bằng 0 và số âm.

## 4. Chọn bisect_left hay bisect_right

- bisect_left: Bằng ngưỡng thuộc mức thấp hơn.
- bisect_right: Bằng ngưỡng thuộc mức cao hơn.

Bảng cước GHN dùng bisect_left vì tính cả ngưỡng.
Bảng xếp loại điểm dùng bisect_right vì đạt ngưỡng
thì được xếp lên mức cao hơn.

## 5. Chặn khối lượng không dương

Thêm vào đầu hàm shipping_fee:

```python
if weight <= 0:
    return f"Khối lượng không hợp lệ: {weight}"
```

Phải kiểm tra trước khi tra bảng để tránh tính
22000 đồng cho kiện có khối lượng không hợp lệ.

## 6. Nếu đổi quy tắc

Nếu từ 500 g trở lên tính mức cước mới thì dùng
bisect_right.

Kiện 500 g khi đó có cước 27000 đồng.

## 7. Độ phức tạp

| Phương pháp | Thời gian xấu nhất | Bộ nhớ phụ |
|---|---|---|
| bisect_left | O(log k) | O(1) |
| if ... elif | O(k) | O(1) |

Trong đó k là số mức cước.
bisect_left sử dụng tìm kiếm nhị phân nên cần ít
phép so sánh hơn khi số mức cước lớn.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| 1 g | 22000 | 22000 |
| 500 g | 22000 | 22000 |
| 501 g | 27000 | 27000 |
| 1000 g | 27000 | 27000 |
| 1001 g | 33000 | 33000 |
| 2000 g | 33000 | 33000 |
| 2001 g | 45000 | 45000 |
| 5000 g | 45000 | 45000 |
| 5001 g | 60000 | 60000 |
| 0 g | Khối lượng không hợp lệ: 0 | Khối lượng không hợp lệ: 0 |
| -50 g | Khối lượng không hợp lệ: -50 | Khối lượng không hợp lệ: -50 |