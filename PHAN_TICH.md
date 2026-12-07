# PHÂN TÍCH LỖI – Session07 Ex01

## 1. Mô phỏng `count()` cũ

Danh sách ban đầu:

```text
ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
```

Code cũ dùng điều kiện `while current.next is not None`. Vì vậy vòng lặp chỉ chạy khi node hiện tại còn node kế tiếp.

| Lần lặp | `current` trước khi xử lý | `total` sau khi tăng | `current` sau khi tiến |
|---|---|---:|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Khi `current` đang ở node `ZM004`, `current.next` là `None`, điều kiện sai nên vòng lặp dừng. Node cuối `ZM004` chưa được đếm, dẫn đến kết quả 3 thay vì 4.

Điều kiện đúng là `while current is not None`. Với điều kiện này, mọi node hiện có, bao gồm node cuối, đều được xử lý.

## 2. Vì sao danh sách rỗng gây `AttributeError`?

Danh sách mới có `head = None`, do đó `current = self.head` cũng là `None`. Code cũ lập tức kiểm tra `current.next`, tức truy cập thuộc tính `next` trên `None`, nên Python phát sinh:

```text
AttributeError: 'NoneType' object has no attribute 'next'
```

Sau khi đổi điều kiện thành `while current is not None`, danh sách rỗng không đi vào vòng lặp. `total` giữ nguyên 0 và hàm trả về 0, không còn lỗi.

## 3. Lỗi trong `find()` cũ

Biến bị thay đổi là `self.head`, tức chính con trỏ đầu danh sách, thay vì một biến duyệt riêng.

Khi gọi `find("ZM003")`:
- Ban đầu `head` trỏ tới `ZM001`.
- So sánh `ZM001`, sau đó dời `head` sang `ZM002`.
- So sánh `ZM002`, sau đó dời `head` sang `ZM003`.
- Gặp `ZM003` ở vị trí 2 và trả về 2 ngay.

Sau lời gọi này, `head` trỏ tới node `ZM003`. Hai node `ZM001` và `ZM002` vẫn còn tồn tại trong bộ nhớ nếu còn tham chiếu tới chúng ở nơi khác; tuy nhiên, trong cấu trúc `Playlist` hiện tại không còn con trỏ nào đi từ `head` tới hai node đó. Chúng đã bị tách khỏi đường liên kết có thể truy cập qua danh sách.

## 4. Vì sao `find("ZM999")` trả về 2?

Sau lần tìm `ZM003`, `head` đã bị dời tới `ZM003`. Lần tìm `ZM999` chỉ duyệt phần còn lại gồm `ZM003` và `ZM004`. Khi hết danh sách, biến `position` đã tăng lên 2. Code cũ trả về `position`, nên kết quả là 2 dù không tìm thấy mã bài.

Theo yêu cầu, không tìm thấy phải trả về `None`.

## 5. Vòng lặp `find()` đúng

Dùng biến cục bộ `current` để duyệt, không thay đổi `self.head`:

```python
position = 0
current = self.head

while current is not None:
    if current.value == code:
        return position
    current = current.next
    position += 1

return None
```

Vòng lặp xử lý cả node cuối. Nếu danh sách rỗng hoặc không có mã cần tìm, hàm kết thúc và trả về `None`.

## 6. Độ phức tạp Big-O

Gọi `n` là số node trong danh sách:

- `count()`: **O(n)** thời gian, vì phải đi qua từng node đúng một lần để đếm.
- `find()`: **O(n)** thời gian trong trường hợp xấu nhất, vì có thể phải duyệt toàn bộ danh sách mới tìm thấy node hoặc kết luận không tồn tại.

Cả hai phương thức dùng một số biến phụ cố định (`current`, `total` hoặc `position`), không tạo cấu trúc lưu trữ phụ theo số lượng node, nên độ phức tạp bộ nhớ phụ là **O(1)**.

## 7. Kết quả mong đợi

```text
Số bài: 4
Vị trí của ZM003: 2
Danh sách phát: ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
Vị trí của ZM999: None
Danh sách phát: ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
Số bài của danh sách mới: 0
```
