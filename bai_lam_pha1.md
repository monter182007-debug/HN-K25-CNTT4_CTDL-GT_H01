# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:Thân Văn Tuyến**
- **Lớp: CNTT4**
- **Link repository:  [github.com/monter182007-debug/HN-K25-CNTT4_CTDL-GT_H09](https://github.com/monter182007-debug/HN-K25-CNTT4_CTDL-GT_H09)**
- **Hệ điều hành (Windows/macOS):Window 10 Pro**
- **Phiên bản Python (gõ `python --version`): Python 3.14.5**

## 4.1. Phân tích độ phức tạp

| Hàm           | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                        |
| -------------- | --------------------------------------- | ----------------------------------------------------------------------------------------- |
| tim_khach_tiem | O(n)                                    | Mã tiêm không có trong danh sách hoặc ở cuối danh sách                           |
| loc_trung      | O(n)                                    | Không có mã bị trùng hoặc mã bị trùng nằm ở cuối danh sách                   |
| goi_het        | O(n)                                    | Duyệt từ đầu dến n bệnh nhân để gọi ra lần lượt n phần tử trong danh sách |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X] huy_tiem
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
la_doi_xung("RAAR")
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Vì hàm trên chỉ kiểm tra len(ma) == 1 còn khi mà len(ma) <=1  thì nó ko xử lý trường hợp đó . Nên khi nó lấy đến khi đồ dài mảng nhỏ hơn 1 nó sẽ chạy xuống trường hợp dưới khiến gây lỗi lấy phần tử ngoài mảng không có chỉ mục
