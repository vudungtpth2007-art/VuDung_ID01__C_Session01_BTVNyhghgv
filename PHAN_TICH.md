# Phân tích lỗi `BoxStack` (`chong_thung.py`)

## 1. Chạy tay kịch bản với mã hiện tại

| Bước | Thao tác | `_items` sau thao tác | Giá trị trả về / Kết quả |
|---|---|---|---|
| 1 | `BoxStack()` | `[]` | Khởi tạo chồng rỗng |
| 2 | `push("TH01")` | `['TH01']` | `None` |
| 3 | `push("TH02")` | `['TH01', 'TH02']` | `None` |
| 4 | `push("TH03")` | `['TH01', 'TH02', 'TH03']` | `None` |
| 5 | `peek()` | `['TH01', 'TH02', 'TH03']` | `'TH01'` |
| 6 | `pop()` | `['TH02', 'TH03']` | `'TH01'` |
| 7 | `size()` | `['TH02', 'TH03']` | `2` |
| 8 | `peek()` | `['TH02', 'TH03']` | `'TH02'` |
| 9 | `pop()` | `['TH03']` | `'TH02'` |
| 10 | `pop()` | `[]` | `'TH03'` |
| 11 | `is_empty()` | `[]` | `True` |
| 12 | `peek()` | `[]` | Lỗi `IndexError: list index out of range` |

- Thùng bị coi là "trên cùng" ở mã hiện tại là **`TH01`** (thùng đặt vào đầu tiên, nằm ở đáy chồng).

## 2. Vị trí đỉnh và điều kiện "vào sau, ra trước" (LIFO)

- Mã hiện tại: `push()` dùng `append()` (đặt ở **cuối list**), còn `pop(0)` và `peek()` dùng chỉ số `0` (lấy/xem ở **đầu list**).
- `push` và `pop` **không** làm việc ở cùng một đầu, nên cấu trúc bị biến thành hàng đợi (FIFO: vào trước, ra trước).
- Để có LIFO ("vào sau, ra trước"), `push`, `pop`, `peek` bắt buộc phải thao tác ở **cùng một đầu** (đỉnh). Với Python `list`, nên đặt đỉnh ở **cuối list** (`append`, `pop()`, `[-1]`) để đạt $O(1)$.

## 3. Số tham chiếu phải dịch và độ phức tạp Big-O

- Với chồng $n$ thùng ở mã cũ (`self._items.pop(0)`):
  - Mỗi lần `pop()` phải dịch **$n - 1$** tham chiếu sang trái.
  - Lấy hết cả chồng $n$ thùng phải dịch: $(n - 1) + (n - 2) + \dots + 0 = \frac{n(n - 1)}{2}$ tham chiếu.
- Big-O:
  - **Trước khi sửa (`pop(0)`)**: `pop()` tốn $O(n)$; lấy hết chồng tốn $O(n^2)$.
  - **Sau khi sửa (`pop()`)**: `pop()` dịch $0$ tham chiếu, tốn $O(1)$; lấy hết chồng tốn $O(n)$.

## 4. Lỗi `peek()` trên chồng rỗng

- Trong mã cũ, `peek()` viết `return self._items[0]` mà không kiểm tra `self.is_empty()`. Khi `_items` rỗng, Python ném lỗi mặc định `IndexError: list index out of range`.
- Sửa theo đặc tả: kiểm tra rỗng trước khi truy cập phần tử cuối:
  ```python
  if self.is_empty():
      raise IndexError("ngăn xếp rỗng")
  return self._items[-1]
  ```

## 5. Các thứ tự lấy ra có thể với 3 thùng (`TH01`, `TH02`, `TH03`)

Khi xếp tuần tự `TH01` -> `TH02` -> `TH03` và có thể lấy xen kẽ, có **5 thứ tự** lấy ra hợp lệ:
1. `TH01, TH02, TH03` (push TH01 -> pop TH01 -> push TH02 -> pop TH02 -> push TH03 -> pop TH03)
2. `TH01, TH03, TH02` (push TH01 -> pop TH01 -> push TH02 -> push TH03 -> pop TH03 -> pop TH02)
3. `TH02, TH01, TH03` (push TH01 -> push TH02 -> pop TH02 -> pop TH01 -> push TH03 -> pop TH03)
4. `TH02, TH03, TH01` (push TH01 -> push TH02 -> pop TH02 -> push TH03 -> pop TH03 -> pop TH01)
5. `TH03, TH02, TH01` (push TH01, TH02, TH03 -> pop TH03, TH02, TH01)

*(Riêng `TH03, TH01, TH02` không thể xảy ra vì sau khi lấy `TH03`, `TH02` nằm trên `TH01` nên `TH02` phải ra trước `TH01`.)*

- **Thứ tự `TH01, TH02, TH03` có xảy ra được không?** **Có** — nếu nhân viên cứ đặt 1 thùng lên rồi lấy ngay thùng đó xuống trước khi đặt thùng tiếp theo.

## 6. Bốn bộ dữ liệu thử và kết quả mong đợi

| STT | Bộ dữ liệu thử | Thao tác | Kết quả mong đợi |
|---|---|---|---|
| 1 | Chồng rỗng | `s = BoxStack(); s.is_empty(); s.size(); s.peek(); s.pop()` | `is_empty() == True`, `size() == 0`; `peek()` và `pop()` đều báo `IndexError("ngăn xếp rỗng")` |
| 2 | Chồng 1 thùng | `s.push("TH01"); s.peek(); s.size(); s.pop(); s.is_empty()` | `peek() == "TH01"`, `size() == 1`, `pop() == "TH01"`, sau đó `is_empty() == True` |
| 3 | `push` sau khi đã `pop` | `push("TH01"), push("TH02"), pop(), push("TH03"), pop(), pop()` | Lần `pop()` đầu ra `"TH02"`; sau khi `push("TH03")`, hai lần `pop()` tiếp ra `"TH03"` rồi `"TH01"` |
| 4 | `peek` liên tiếp hai lần | `push("TH01"), push("TH02"), peek(), peek(), size()` | Cả hai lần `peek()` đều trả về `"TH02"`, `size()` vẫn là `2` |

## 7. Đổi sang cài đặt bằng chuỗi nút (danh sách liên kết đơn)

- Đỉnh nên đặt ở **`head`** (đầu danh sách liên kết).
  - **Vì sao:** Thêm nút mới vào `head` (`push`), xóa nút ở `head` (`pop`) và đọc `head.value` (`peek`) đều chỉ cần đổi con trỏ ở đầu danh sách nên đạt **$O(1)$**. Nếu đặt đỉnh ở `tail`, khi `pop()` ở danh sách liên kết đơn phải duyệt từ `head` để tìm nút ngay trước `tail`, tốn **$O(n)$**.
- **Máy quét có phải sửa gì không?** **Không**, miễn là lớp `BoxStack` giữ nguyên giao diện (tên lớp, các phương thức `push`, `pop`, `peek`, `is_empty`, `size` và lỗi `IndexError("ngăn xếp rỗng")`), vì máy quét chỉ gọi qua giao diện ADT mà không phụ thuộc cấu trúc lưu trữ bên trong.
