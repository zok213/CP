# Chủ Đề 1.1 — Kiểu Dữ Liệu Cơ Bản & Complexity Thực Tế

**Tại sao phải học complexity trước khi học thuật toán:**
Không biết complexity thực tế của từng operation → không thể estimate xem solution có pass TL không → submit và chờ đợi → mất thời gian trong contest. Phải có thể estimate "solution này ~O(?) với constant ~? → với N = 10⁵ và TL = 2s, có pass không?" trong đầu, không cần tính.

### `list` — Dynamic Array:

Bên dưới là C array với over-allocation. Khi `append()` vượt capacity, Python allocate array mới với size gấp ~1.125 lần (Python 3.11+ thay đổi growth factor từ ~1.5× để giảm waste), copy tất cả elements sang. Amortized O(1) per append.

Complexity thực tế mọi operation của list:
- `a[i]` = O(1), constant ~1 ns
- `len(a)` = O(1), stored as field
- `a.append(x)` = O(1) amortized, có thể O(N) khi resize
- `a.pop()` = O(1) — giảm len, không resize
- `a.pop(0)` = **O(N)** — TUYỆT ĐỐI KHÔNG DÙNG làm queue
- `a.insert(i, x)` = O(N) — shift elements
- `a[i:j]` = O(j-i) — tạo list mới, copy elements
- `x in a` = O(N) — linear scan
- `a.sort()` = O(N log N) — Timsort, stable, in-place
- `sorted(a)` = O(N log N) — Timsort, trả về list mới
- `a + b` = O(len(a) + len(b)) — tạo list mới
- `a.extend(b)` = O(len(b)) — add vào cuối, efficient hơn `a += b` tạo list mới
- `a.reverse()` = O(N) — in-place
- `a.copy()` = O(N) — shallow copy
- `a[:]` = O(N) — equivalent to copy

Pre-allocation khi biết size: `arr = [0] * n` là O(N) nhưng rất nhanh (một C memset), tốt hơn nhiều so với append N lần. Dùng khi biết trước size.

**Deep Dive Code: Khởi tạo mảng**
```python
# TỐT (O(N) cực nhanh nhờ C memset): Biết trước kích thước
n = 10**5
arr = [0] * n 

# CHẬM HƠN: Phải resize liên tục
arr = []
for i in range(n):
    arr.append(0)
```

### `dict` — Hash Table:

CPython 3.7+ dict là insertion-ordered, implemented bằng compact hash table (indices array + entries array) — cải thiện cache locality so với open addressing truyền thống. Load factor ~2/3.

Complexity:
- `d[k]` = O(1) average, O(N) worst case (hash collision — hiếm gặp với Python built-in types)
- `k in d` = O(1) average
- `d[k] = v` = O(1) average
- `del d[k]` = O(1) average
- `d.keys()`, `d.values()`, `d.items()` = O(1) — trả về view, không copy
- `list(d.keys())` = O(N) — materializes view
- Iteration = O(N)

Khi dùng tuple làm key: `d[(i,j)]` và `d[i,j]` equivalent. Python auto-packs thành tuple. Hash của tuple = combine hash của elements.

### `set` — Hash Set:

Same implementation as dict nhưng không có values. Tất cả operations tương tự dict. Set operations:
- `a | b` (union) = O(len(a) + len(b))
- `a & b` (intersection) = O(min(len(a), len(b)))
- `a - b` (difference) = O(len(a))
- `a ^ b` (symmetric difference) = O(len(a) + len(b))
- Tất cả đều implemented trong C — efficient

### `deque` — Double-ended Queue:

Implemented bằng doubly-linked list của fixed-size blocks (64 elements/block). Append/pop ở cả hai đầu là O(1) true (không amortized). Random access `deque[i]` là O(N) — không dùng làm mảng.

Khi nào dùng deque thay list:
- BFS queue: luôn dùng deque (vì `popleft()` O(1))
- Sliding window maximum/minimum với monotonic deque
- Bất kỳ khi nào cần thêm/xóa ở cả hai đầu

Khi nào KHÔNG dùng deque:
- Cần random access: dùng list
- Chỉ thêm/xóa ở một đầu: list đủ và nhanh hơn (better cache locality)

**Deep Dive Code: BFS Queue Pattern**
```python
from collections import deque

q = deque()
q.append(start_node)
visited = {start_node}

while q:
    u = q.popleft() # O(1) thao tác
    for v in adj[u]:
        if v not in visited:
            visited.add(v)
            q.append(v)
```

### `defaultdict` và `Counter`:

`defaultdict(int)`: khi access key chưa có, tự tạo với giá trị `int()` = 0. Không cần check `if k not in d`. Nhanh hơn `dict.get(k, 0)` trong loop vì tránh Python function call overhead.

`Counter`: subclass của dict, `_count_elements()` là C function — nhanh hơn manual loop `for x in arr: cnt[x] += 1`. `most_common(k)` dùng `heapq.nlargest` internally. Hỗ trợ arithmetic: `c1 + c2`, `c1 - c2`, `c1 & c2` (intersection, min counts), `c1 | c2` (union, max counts).

**Deep Dive Code: `defaultdict` và `Counter`**
```python
from collections import defaultdict, Counter

# defaultdict(int): Không bao giờ dính KeyError
freq = defaultdict(int)
for x in arr:
    freq[x] += 1  # Không cần `if x not in freq`

# Counter: Đỉnh cao của đếm tần suất (C-backed)
c = Counter(arr)  # Chạy ở C-level, nhanh hơn loop trên rất nhiều
print(c.most_common(3)) # Lấy 3 phần tử xuất hiện nhiều nhất (dùng heapq ngầm định)
```

---


### 🧠 LÝ THUYẾT BỔ SUNG CHUYÊN SÂU (Memory & Internals)
**1. Tại sao Python ngốn RAM? (Memory Overhead)**
- Một số `int` trong C chỉ tốn 4 bytes. Trong Python, `sys.getsizeof(1)` tốn tới **28 bytes** (vì mọi thứ đều là Object, chứa reference count, type pointer).
- Một `list` trống tốn 56 bytes, mỗi phần tử thêm 8 bytes pointer.
- Tránh lưu một Object hoặc Class tự định nghĩa vào `list` khi CP (quá chậm và tốn RAM). Hãy lưu `tuple` hoặc mảng 1D dẹp (flatten array).

**2. Shallow Copy vs Deep Copy**
- Khi dùng `a = b.copy()` hoặc `a = b[:]`, Python chỉ copy các reference. Nếu mảng là mảng 2D (`a = [[0]*5]*5`), khi thay đổi `a[0][0] = 1`, toàn bộ cột 0 sẽ biến thành 1 vì chúng trỏ cùng một vùng nhớ.
- **Cách khởi tạo mảng 2D an toàn:** `arr = [[0] * M for _ in range(N)]`.

**3. `tuple` - Bất biến và Caching**
- `tuple` nhanh hơn `list`, sinh ra ít overhead hơn. Rất hợp làm Key cho Hash Map/Dict.


---
### Hành động cụ thể:
Benchmark tất cả operations trên máy cá nhân. Không phải đọc — phải đo. Tạo file `benchmarks/data_structures.py`, measure:
- List append 10⁶ lần vs pre-allocated list
- `x in list` vs `x in set` với N = 10⁴
- `list.pop(0)` N lần vs `deque.popleft()` N lần
- dict lookup 10⁶ lần vs list lookup

Ghi số liệu xuống. Các con số này sẽ trở thành intuition của bạn.

### Mốc kiểm tra:
Không nhìn tài liệu, trả lời 10 câu hỏi complexity (ví dụ: "list.insert(0, x) là O(?)", "set intersection của hai set size N là O(?)"). Pass 9/10.


---
## 🎯 BÀI TẬP THỰC HÀNH (Tuyển tập tinh hoa)
> **Cách học:** Tập trung vào kỹ năng sử dụng `dict`, `set`, `deque`, `Counter`. Tuyệt đối không dùng `list.pop(0)`.

1. **[CF 4C] Registration System** (Dict / Hash Map) - https://codeforces.com/problemset/problem/4/C
2. **[CF 855A] Tom Riddle's Diary** (Set cơ bản) - https://codeforces.com/problemset/problem/855/A
3. **[CF 141A] Amusing Joke** (Counter / Dict) - https://codeforces.com/problemset/problem/141/A
4. **[CF 520A] Pangram** (Set) - https://codeforces.com/problemset/problem/520/A
5. **[CF 785A] Anton and Polyhedrons** (Dict) - https://codeforces.com/problemset/problem/785/A
6. **[CF 118A] String Task** (List comprehension) - https://codeforces.com/problemset/problem/118/A
7. **[CSES 1621] Distinct Numbers** (Set) - https://cses.fi/problemset/task/1621
8. **[CF 1374C] Move Brackets** (Stack / Deque) - https://codeforces.com/problemset/problem/1374/C
9. **[CF 514A] Chewbaсca and Number** (List manipulation) - https://codeforces.com/problemset/problem/514/A
10. **[CF 34B] Sale** (List / Sort) - https://codeforces.com/problemset/problem/34/B
11. **[CF 443A] Anton and Letters** (Set parsing) - https://codeforces.com/problemset/problem/443/A
12. **[CF 43A] Football** (Dict max count) - https://codeforces.com/problemset/problem/43/A
13. **[CF 1512A] Spy Detected!** (Counter) - https://codeforces.com/problemset/problem/1512/A
14. **[CF 1200A] Hotelier** (Mảng đánh dấu / Mô phỏng) - https://codeforces.com/problemset/problem/1200/A
15. **[CF 158B] Taxi** (Counter / Tham lam) - https://codeforces.com/problemset/problem/158/B
