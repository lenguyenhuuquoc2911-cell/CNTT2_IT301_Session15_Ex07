# Phân tích lỗi: gom chuyến theo quận

## 1. Chạy tay kịch bản (mã hiện tại)

Với `districts = ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"]`, đặt `L` là đối tượng list duy nhất do `dict.fromkeys(districts, [])` tạo ra. Mã hiện tại chạy qua bảy chuyến như sau:

| Chuyến | groups sau chuyến |
|---|---|
| (khởi tạo) | `Ba Đình`, `Cầu Giấy`, `Hai Bà Trưng` cùng trỏ tới `L = []` |
| `("CX101", "Ba Đình")` | Cả ba quận cùng trỏ tới `L = ['CX101']` (chưa có `"Khác"`) |
| `("CX102", "Cầu Giấy")` | Cả ba quận cùng trỏ tới `L = ['CX101', 'CX102']` |
| `("CX103", "Ba Đình")` | Cả ba quận cùng trỏ tới `L = ['CX101', 'CX102', 'CX103']` |
| `("CX104", "Long Biên")` | Ba quận vẫn là `L = ['CX101', 'CX102', 'CX103']`; tạo list mới `K1 = ['CX104']` cho `"Khác"` |
| `("CX105", "Cầu Giấy")` | Cả ba quận cùng trỏ tới `L = ['CX101', 'CX102', 'CX103', 'CX105']`; `"Khác"` vẫn là `K1 = ['CX104']` |
| `("CX106", "Ba Đình")` | Cả ba quận cùng trỏ tới `L = ['CX101', 'CX102', 'CX103', 'CX105', 'CX106']`; `"Khác"` vẫn là `K1 = ['CX104']` |
| `("CX107", "Gia Lâm")` | Ba quận vẫn là `L = ['CX101', 'CX102', 'CX103', 'CX105', 'CX106']`; tạo list mới `K2 = ['CX107']` ghi đè `"Khác"` (mất `CX104`) |

**Số đối tượng list khác nhau trong `groups`:**
Sau bảy chuyến, `groups` có 4 khóa nhưng chỉ có **2 đối tượng list khác nhau**:

- **1 đối tượng list `L`** dùng chung cho cả `"Ba Đình"`, `"Cầu Giấy"`, `"Hai Bà Trưng"`.
- **1 đối tượng list `K2`** dành riêng cho `"Khác"`.

Kiểm chứng bằng `id(...)` trong Python:

```python
print({k: id(v) for k, v in groups.items()})
print("Số list khác nhau:", len({id(v) for v in groups.values()}))