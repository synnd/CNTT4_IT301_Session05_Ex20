# Phân tích và thiết kế: tối ưu báo cáo cuối ca

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `summary_fast` |trips : list các tuple, top : int |tuple(tổn số tiền, số cuốc hủy, list mã cuốc) |Danh sách rỗng trả (0,0,[]) top=0 trả list rỗng |
| `shift_report` |trips: list, top : int |chuỗi báo cáo cuối ca |không có cuốc hoàn thành |

## 2. Các đoạn của summary_slow

| Đoạn | Việc làm | Thao tác list | Số tham chiếu chép / dịch | Big-O |
|---|---|---|---|---|
|done = done + [trip] |Thêm cuốc vào list |+ |chép n phần tử toognr cộng |O(n²) |
|list(done) |Sao chép danh sách |list() |n |O(n) |
|done.remove(trip) |xóa cuốc hủy |remove() |có thể dịch n phần tử mỗi lần |O(n) |
|queue = list(done)|Sao chép danh sách |list() |n |O(n) |
| queue.pop(0)|Lấy phần tử đầu |pop(0) |dịch các phần tử còn lại |O(n) |
|latest.insert(0, trip[0])|Chèn mã vào đầu |insert(0) |dịch các phần tử hiện có |O(n) |
|latest[:top] |lấy top mã |slicing | tối đa top phần tử| O(n)|

## 3. remove với cuốc giống hệt nhau
- ví dụ
trips = [
    ("BK1", "DONE", 20000),
    ("BK2", "CANCELLED", 0),
    ("BK2", "CANCELLED", 0)
]
done.remove(("BK2", "CANCELLED", 0))
Python xóa phần tử đầu tiên có giá trị bằng tuple được truyền vào.

Nếu có hai tuple giống hệt nhau, remove() chỉ xóa một phần tử mỗi lần gọi.

## 4. Thiết kế summary_fast
Ý tưởng: Duyệt danh sách hai lần, không xóa, không chèn đầu danh sách và không sao chép toàn bộ dữ liệu.
- Lần 1: Tính tổng tiền, đếm cuốc hủy và đếm cuốc hoàn thành.
- Tính số mã cần lấy theo top.
- Lần 2: Duyệt ngược danh sách, gặp cuốc hoàn thành thì thêm mã bằng append().
- Trả về kết quả.

## 5. Độ phức tạp

| Bản | Thời gian | Bộ nhớ phụ |
|---|---|---|
| summary_slow |O(n²) | O(n)|
| summary_fast | O(n)|O(top), tối đaO(n)  |

## Nghiên cứu mở rộng

tracemalloc:

import time
import tracemalloc


def measure(func, trips, top):
    tracemalloc.start()

    start = time.perf_counter()
    func(trips, top)
    elapsed = time.perf_counter() - start

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return elapsed, peak / 1024


for n in [2000, 4000, 8000]:
    trips = [
        (f"BK{k}", "CANCELLED" if k % 7 == 0 else "DONE",
         20000 + k % 5 * 1000)
        for k in range(n)
    ]

    slow_time, slow_mem = measure(summary_slow, trips, 3)
    fast_time, fast_mem = measure(summary_fast, trips, 3)

    print(f"n = {n}")
    print(f"Slow: {slow_time:.6f}s, {slow_mem:.2f} KB")
    print(f"Fast: {fast_time:.6f}s, {fast_mem:.2f} KB")

| n | Thời gian chậm | Thời gian nhanh | Bộ nhớ đỉnh chậm | Bộ nhớ đỉnh nhanh |
|---|---|---|---|---|
| 2.000 |  0.019919s| 0.000288s|31.30 KB |0.09 KB |
| 4.000 |0.000288s | 0.000511s| 62.55 KB | 0.03 KB|
| 8.000 |0.320223s |0.001011s | 125.05 KB| 0.03 KB |

Phiên bản Python và máy đo:

Giải thích gửi nhóm sản phẩm:
Bản báo cáo cũ sử dụng nhiều thao tác sao chép, xóa và dịch chuyển phần tử trong danh sách, khiến thời gian xử lý tăng nhanh khi số lượng cuốc lớn.

Nhóm đã thay thế bằng giải pháp duyệt danh sách hai lần, sử dụng append() và đọc ngược theo chỉ số. Giải pháp mới giảm độ phức tạp từ O(n²) xuống O(n), không thay đổi dữ liệu đầu vào và vẫn đảm bảo kết quả giống bản cũ.

Cần kiểm thử dữ liệu ngẫu nhiên và đo thời gian, bộ nhớ trên nhiều kích thước dữ liệu trước khi triển khai chính thức.
Nguồn đã đọc:

1. Python Documentation – Data Structures.
2. Python Documentation – tracemalloc – Trace memory allocations
