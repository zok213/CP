# Chủ Đề 1.2 — Sorting: Timsort & `bisect`

**Tại sao sorting là nền tảng:**
Sorting xuất hiện trong ~40% bài CP, hoặc trực tiếp hoặc là preprocessing step. Hiểu Timsort giải thích tại sao built-in sort nhanh hơn bất kỳ sort tự viết bằng Python nào, và cho phép bạn tận dụng properties của Timsort (nearly-sorted data).

### Timsort — Cơ Chế:
Timsort là hybrid của merge sort và insertion sort, được thiết kế bởi Tim Peters năm 2002 cho Python (sau đó adopted bởi Java, Android). Key insight: data thực tế thường có "natural runs" — đoạn đã sorted. Timsort:
1. Scan array, nhận diện natural runs (ascending hoặc descending). Đảo ngược descending runs.
2. Với runs quá ngắn (<64 elements), mở rộng bằng insertion sort (fast cho small arrays do cache efficiency).
3. Merge runs theo "merge stack" với invariant đảm bảo merge ratio tối ưu.

Complexity: O(N log N) worst case, O(N) best case (fully sorted). Stable (preserve relative order of equal elements — quan trọng cho multi-key sort).
Hệ quả CP: bài có input "nearly sorted" thực ra chạy nhanh hơn O(N log N). Không phải concern thường, nhưng tốt để biết.

### `key` parameter — Schwartzian Transform:
`sorted(arr, key=f)`: Python không gọi `f` trong mỗi comparison. Thay vào đó: (1) gọi `f(x)` cho mỗi `x` một lần → list of keys, (2) sort keys (C-level), (3) reconstruct array theo key order. Total: N calls to `f` + C-level sort. Efficient hơn custom comparator.

Multi-key sort: `key=lambda x: (-x[0], x[1])` — sort theo x[0] giảm dần, ties theo x[1] tăng dần. Không cần `cmp_to_key` cho hầu hết trường hợp. Dùng `functools.cmp_to_key` chỉ khi comparator thực sự không reducible về key function.

**Deep Dive Code: Multi-key Sort**
```python
points = [(1, 5), (2, 3), (1, 2), (3, 4)]

# Yêu cầu: Sort ưu tiên x tăng dần. Nếu x bằng nhau, sort y giảm dần.
# Không dùng cmp_to_key trừ khi thật sự quá phức tạp. Dùng Tuple Trick:
points.sort(key=lambda p: (p[0], -p[1]))
# Kết quả: [(1, 5), (1, 2), (2, 3), (3, 4)]
```

### `bisect` — Binary Search C-backed:
Module `bisect` implement binary search trong `_bisectmodule.c` (C). Nhanh hơn tự viết binary search bằng Python 2–3 lần.

- `bisect_left(a, x)`: tìm index nhỏ nhất `i` sao cho `a[i] >= x`. Equivalent với `lower_bound` trong C++. Precondition: `a` phải sorted.
- `bisect_right(a, x)`: tìm index nhỏ nhất `i` sao cho `a[i] > x`. Equivalent với `upper_bound`.

**Patterns quan trọng phải thuộc lòng:**
- Đếm phần tử `< x`: `bisect_left(a, x)`
- Đếm phần tử `<= x`: `bisect_right(a, x)`
- Đếm phần tử `== x`: `bisect_right(a, x) - bisect_left(a, x)`
- Đếm phần tử trong `[lo, hi]`: `bisect_right(a, hi) - bisect_left(a, lo)`
- Phần tử nhỏ nhất `>= x` (lower_bound): `a[bisect_left(a, x)]` nếu index valid
- Phần tử lớn nhất `<= x` (upper_bound-1): `a[bisect_right(a, x) - 1]` nếu index valid

Cả hai function nhận optional `lo` và `hi` parameters để search trong sub-range — dùng khi bạn biết answer trong khoảng cụ thể.

**Deep Dive Code: Bí kíp đếm phần tử cực nhanh**
```python
from bisect import bisect_left, bisect_right

a = [1, 2, 4, 4, 4, 6, 8] # MẢNG PHẢI SORTED TRƯỚC!

x = 4
# 1. Có bao nhiêu phần tử < x?
print(bisect_left(a, x)) # Output: 2

# 2. Có bao nhiêu phần tử <= x?
print(bisect_right(a, x)) # Output: 5

# 3. Có bao nhiêu phần tử == x?
print(bisect_right(a, x) - bisect_left(a, x)) # Output: 3

# 4. Có bao nhiêu phần tử nằm trong khoảng [L, R]?
L, R = 3, 7
print(bisect_right(a, R) - bisect_left(a, L)) # Output: 4
```

### `insort_left` / `insort_right`:
Insert phần tử vào sorted list giữ sort order. Tìm vị trí O(log N) bằng binary search + insert O(N) do shift. Chỉ dùng khi N nhỏ (< 1000). Với N lớn: dùng SortedList từ `sortedcontainers` library (nếu available) hoặc BIT/SegTree.

---


### 🧠 LÝ THUYẾT BỔ SUNG CHUYÊN SÂU (Timsort & Binary Search)
**1. Float Binary Search (Tìm kiếm nhị phân trên số thực)**
- Tuyệt đối không dùng `while r - l > 1e-7` vì có thể gây ra Infinite Loop (do sai số dấy phẩy động của float).
- **Pattern chuẩn:** Luôn lặp cố định 100 lần. `100` lần chia đôi là đủ để độ chính xác đạt $10^{-30}$, vượt mọi yêu cầu của CP.
```python
l, r = 0.0, 1e9
for _ in range(100):
    mid = (l + r) / 2
    if check(mid):
        l = mid
    else:
        r = mid
```

**2. Bisect trên mảng giảm dần**
`bisect` mặc định chỉ chạy trên mảng tăng dần. Nếu mảng giảm dần:
- Cách 1: Đảo mảng (O(N)).
- Cách 2: Nhân các phần tử với `-1` để biến thành mảng tăng dần.
- Cách 3: Tự viết hàm `binary search` tùy chỉnh O(log N).


---
### Hành động cụ thể:
Làm 15 bài CF 900–1200 có tag "sortings" + 10 bài có tag "binary search" (trên sorted array, không phải binary search on answer — cái đó ở giai đoạn sau). Sau mỗi bài: ghi lại pattern đã dùng từ list patterns ở trên.

### Mốc kiểm tra:
Nhìn vào 5 bài CF 1000–1200 với sorting/bisect, trong 30 giây per bài nhận ra pattern nào trong danh sách trên được dùng.


---
## 🎯 BÀI TẬP THỰC HÀNH (Tuyển tập tinh hoa)
> **Cách học:** Tập sử dụng `key=lambda` cho các bài Sort phức tạp, tuyệt đối dùng `bisect` cho các bài tìm kiếm nhị phân trên mảng.

1. **[CF 456A] Laptops** (Sort) - https://codeforces.com/problemset/problem/456/A
2. **[CF 160A] Twins** (Sort) - https://codeforces.com/problemset/problem/160/A
3. **[CSES 1084] Apartments** (Sort + Two Pointers) - https://cses.fi/problemset/task/1084
4. **[CSES 1090] Ferris Wheel** (Sort) - https://cses.fi/problemset/task/1090
5. **[CSES 1619] Restaurant Customers** (Sort / Sweep line) - https://cses.fi/problemset/task/1619
6. **[CF 706B] Interesting drink** (Bisect siêu kinh điển) - https://codeforces.com/problemset/problem/706/B
7. **[CF 474B] Worms** (Prefix Sum + Bisect) - https://codeforces.com/problemset/problem/474/B
8. **[CF 492B] Vanya and Lanterns** (Sort + Float Binary Search) - https://codeforces.com/problemset/problem/492/B
9. **[CF 1360B] Honest Coach** (Sort) - https://codeforces.com/problemset/problem/1360/B
10. **[CF 1097B] Petr and a Combination Lock** (Sort / Backtracking) - https://codeforces.com/problemset/problem/1097/B
11. **[CF 230B] T-primes** (Binary Search siêu chuẩn) - https://codeforces.com/problemset/problem/230/B
12. **[CF 451B] Sort the Array** (Reverse subarray checking) - https://codeforces.com/problemset/problem/451/B
13. **[CF 337A] Puzzles** (Sort + Sliding window) - https://codeforces.com/problemset/problem/337/A
14. **[CF 1324C] Frog Jumps** (Binary Search trên Answer) - https://codeforces.com/problemset/problem/1324/C
15. **[CSES 1620] Factory Machines** (Binary Search the Answer) - https://cses.fi/problemset/task/1620
