# Chủ Đề 1.3 — Prefix Sum, Difference Array, Two-Pointer, Sliding Window

**Tại sao nhóm này học cùng nhau:**
Bốn kỹ thuật này đều giải quyết cùng một class problem: "queries/updates trên range của array". Chúng tạo thành spectrum từ static (prefix sum, O(1) query sau O(N) build) đến dynamic (sliding window, O(N) total). Học cùng nhau để biết khi nào dùng cái nào.

### Prefix Sum — Cơ Chế và Variants:
Ý tưởng: precompute `pre[i] = sum(arr[0..i-1])` để answer "sum(arr[l..r]) = pre[r+1] - pre[l]" trong O(1). Trade-off: O(N) build time + O(N) memory vs O(1) query. Chỉ works với static arrays (không update sau khi build).

`itertools.accumulate()` trong Python: C-backed, nhanh hơn tự viết loop. `list(accumulate(arr))` tạo prefix sum array. Có thể custom operation: `accumulate(arr, min)` cho prefix minimum, `accumulate(arr, operator.xor)` cho prefix XOR.

**Variants:**
- Prefix XOR: `pre_xor[i] = arr[0] ^ arr[1] ^ ... ^ arr[i-1]`. XOR trên range [l,r] = `pre_xor[r+1] ^ pre_xor[l]`. Dùng trong bài "xor của subarray".
- Prefix count: đếm số lần điều kiện thỏa trong prefix. Ví dụ: `pre_pos[i]` = số phần tử dương trong arr[0..i-1].
- 2D prefix sum: `pre[i][j] = sum(grid[0..i-1][0..j-1])`. Query rectangle [r1,c1,r2,c2] = inclusion-exclusion trong O(1). Build O(NM). Pattern nhận dạng: "sum/count trong rectangle, nhiều queries".

**Deep Dive Code: 1D Prefix Sum (1-indexed tốt nhất)**
```python
# 1-indexed tránh lỗi index out of bounds khi l=0
arr = [0] + [3, 1, 4, 1, 5]
pre = [0] * len(arr)
for i in range(1, len(arr)):
    pre[i] = pre[i-1] + arr[i]

# Query tổng [L, R] (1-indexed)
L, R = 2, 4
total = pre[R] - pre[L-1] # arr[2]+arr[3]+arr[4] = 1+4+1 = 6
```

**Deep Dive Code: C-backed Prefix Sum với `accumulate`**
```python
from itertools import accumulate
arr = [3, 1, 4, 1, 5]
pre = list(accumulate(arr)) # Nhanh hơn vòng lặp Python
# Tính Prefix XOR: list(accumulate(arr, operator.xor))
```

### Difference Array — Inverse của Prefix Sum:
Khi cần "range update, point query" (thêm val vào arr[l..r] nhiều lần, sau đó query arr[i]), difference array là O(1) per update + O(N) reconstruct. `diff[l] += val; diff[r+1] -= val;` → `prefix_sum(diff) = arr` sau tất cả updates.

Khi nào dùng: bài "offline range updates, sau đó query all positions" hoặc "apply N range additions, then print final array".
2D difference array: range update trên rectangle với O(1) per update, O(NM) reconstruct.

**Deep Dive Code: Difference Array**
```python
n = 5 # Kích thước mảng
diff = [0] * (n + 2) # +2 để an toàn với 1-indexed

def range_add(l, r, val):
    diff[l] += val
    diff[r + 1] -= val

range_add(1, 3, 10)
range_add(2, 4, 5)

# Khôi phục mảng gốc
arr = [0] * (n + 1)
for i in range(1, n + 1):
    arr[i] = arr[i-1] + diff[i]
```

### Two-Pointer — Cơ Chế Đúng:
Two-pointer không phải "dùng hai biến l và r". Cái quan trọng là invariant: cả `l` và `r` chỉ di chuyển một chiều (không bao giờ lùi). Vì vậy, tổng movement của cả hai là O(N), dù có bao nhiêu iterations trong vòng lặp.

Điều kiện để two-pointer áp dụng: bài có "monotone property" — khi window [l,r] thỏa condition và `r` tăng, condition thay đổi theo một hướng nhất định (xấu đi hoặc tốt lên). Nếu không có monotone property, không thể dùng two-pointer.

Cách xác định "move l hay r": Khi condition không thỏa, xác định "tôi cần window nhỏ hơn hay bắt đầu từ điểm khác?" → move l. Khi cần extend window → move r. Luôn nghĩ về invariant: "sau mỗi iteration, điều gì đúng về l và r?"

### Sliding Window Maximum/Minimum — Monotonic Deque:
Window size cố định k. Naive: max của mỗi window O(k) → tổng O(Nk). Với monotonic deque: O(N) tổng.

Invariant của monotonic deque: deque luôn giảm dần (cho maximum). Khi thêm element mới `arr[r]`:
1. Pop phần tử cuối deque nếu ≤ `arr[r]` (chúng sẽ không bao giờ là maximum khi `arr[r]` còn trong window)
2. Push `r` vào deque
3. Pop phần tử đầu nếu nằm ngoài window (index < l)
4. Maximum của window = `arr[deque[0]]`

Tại sao lưu indices thay vì values: cần biết khi nào element ra khỏi window (khi index < l).

**Deep Dive Code: Monotonic Deque (Sliding Window Maximum)**
```python
from collections import deque

def maxSlidingWindow(nums, k):
    q = deque() # Lưu TRỤC TỌA ĐỘ (indices), không lưu value
    res = []
    
    for i in range(len(nums)):
        # 1. Bỏ các phần tử <= nums[i] ở đuôi (chúng không bao giờ là max)
        while q and nums[q[-1]] <= nums[i]:
            q.pop()
        
        # 2. Thêm current index vào đuôi
        q.append(i)
        
        # 3. Loại phần tử ở đầu nếu nó đã tuột khỏi window
        if q[0] <= i - k:
            q.popleft()
            
        # 4. Khi window đủ size, cập nhật kết quả
        if i >= k - 1:
            res.append(nums[q[0]])
            
    return res
```

---


### 🧠 LÝ THUYẾT BỔ SUNG CHUYÊN SÂU (2D Prefix & Invariants)
**1. 2D Prefix Sum (Mảng cộng dồn 2 chiều)**
Dùng để tính tổng một vùng hình chữ nhật O(1) sau O(NM) khởi tạo.
- Khởi tạo: `P[i][j] = P[i-1][j] + P[i][j-1] - P[i-1][j-1] + A[i][j]`
- Truy vấn hình chữ nhật `(r1, c1)` tới `(r2, c2)`: 
`Sum = P[r2][c2] - P[r1-1][c2] - P[r2][c1-1] + P[r1-1][c1-1]`

**2. Phân tích độ phức tạp Two Pointers (Amortized)**
Tuy code có chứa 2 vòng lặp lồng nhau (vòng `for` l, vòng `while` r), độ phức tạp không phải $O(N^2)$.
Do `r` chỉ tăng không giảm, tổng số bước nhảy của `r` tối đa là $N$. Vậy tổng số lần lặp là $2N$, suy ra $O(N)$.

**3. Difference Array 2D (Mảng hiệu 2 chiều)**
Dùng khi có lệnh "Cộng giá trị V vào một vùng chữ nhật":
`diff[r1][c1] += V`
`diff[r2+1][c1] -= V`
`diff[r1][c2+1] -= V`
`diff[r2+1][c2+1] += V`
Sau đó dùng Prefix Sum 2D để khôi phục mảng gốc.


---
### Hành động cụ thể:
Làm 10 bài prefix sum CF 900–1200. Làm 10 bài two-pointer CF 1000–1300. Làm 8 bài sliding window maximum CF 1100–1400. Sau mỗi bài, viết một câu: "Bài này dùng kỹ thuật X vì property Y." Nếu không viết được câu này, chưa hiểu đủ.

### Mốc kiểm tra:
Nhìn vào bài mới, trong 2 phút xác định: (a) đây là prefix sum, two-pointer, sliding window, hay difference array? (b) Tại sao? Làm 5 bài không nhìn tag, đúng 4/5.


---
## 🎯 BÀI TẬP THỰC HÀNH (Tuyển tập tinh hoa)
> **Cách học:** Vẽ mảng ra giấy trước khi code. Chú ý 1-indexed cho Prefix Sum để không bị dính chưởng `IndexError`.

1. **[CSES 1646] Static Range Sum Queries** (Prefix Sum cơ bản nhất) - https://cses.fi/problemset/task/1646
2. **[CSES 1652] Forest Queries** (2D Prefix Sum) - https://cses.fi/problemset/task/1652
3. **[CF 313B] Ilya and Queries** (Prefix Sum) - https://codeforces.com/problemset/problem/313/B
4. **[CF 433B] Kuriyama Mirai's Stones** (Prefix Sum + Sort) - https://codeforces.com/problemset/problem/433/B
5. **[CF 279B] Books** (Two Pointers / Prefix Sum) - https://codeforces.com/problemset/problem/279/B
6. **[CF 295A] Greg and Array** (Difference Array - Mảng hiệu CỰC HAY) - https://codeforces.com/problemset/problem/295/A
7. **[CF 816B] Karen and Coffee** (Difference Array + Prefix Sum) - https://codeforces.com/problemset/problem/816/B
8. **[CF 1006C] Three Parts of the Array** (Two Pointers) - https://codeforces.com/problemset/problem/1006/C
9. **[CSES 1640] Sum of Two Values** (Two pointers / Dict) - https://cses.fi/problemset/task/1640
10. **[CF 1341B] Nastya and Door** (Sliding Window) - https://codeforces.com/problemset/problem/1341/B
11. **[CF 276C] Little Girl and Maximum Sum** (Difference Array + Greedy) - https://codeforces.com/problemset/problem/276/C
12. **[CF 266B] Queue at the School** (Mô phỏng Sweep / Two pointer logic) - https://codeforces.com/problemset/problem/266/B
13. **[CF 580A] Kefa and First Steps** (Two Pointer mảng con tăng dài nhất) - https://codeforces.com/problemset/problem/580/A
14. **[CF 381A] Sereja and Dima** (Hai con trỏ hai đầu) - https://codeforces.com/problemset/problem/381/A
15. **[CF 271B] Prime Matrix** (Prefix logic + Sieve 2D) - https://codeforces.com/problemset/problem/271/B
