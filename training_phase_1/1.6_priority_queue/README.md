# Chủ Đề 1.6 — `collections.heapq`: Priority Queue Cơ Bản

**Tại sao học ở Giai đoạn 1 (không phải 2):**
`heapq` cần cho một số greedy algorithms và sẽ là foundation cho Dijkstra ở Giai đoạn 2. Học sớm để khi cần Dijkstra, không phải học heap từ đầu.

### `heapq` Internals:

Python's `heapq` là min-heap. Implemented bằng C (`_heapqmodule.c`). Binary heap trên list: `heap[k] <= heap[2k+1]` và `heap[k] <= heap[2k+2]` (0-indexed). Parent của node `i`: `(i-1)//2`. Children của node `i`: `2i+1` và `2i+2`.

Operations và complexity:
- `heappush(heap, x)`: O(log N) — add vào cuối, bubble up
- `heappop(heap)`: O(log N) — remove root (minimum), put last element at root, bubble down
- `heapify(list)`: O(N) — không phải N×heappush! Bottom-up construction
- `heappushpop(heap, x)`: O(log N), tốt hơn push + pop riêng lẻ
- `heapreplace(heap, x)`: O(log N), equivalent `heappop + heappush` nhưng một thao tác
- `nsmallest(k, iterable)`: O(N + k log N) với k nhỏ (heap), O(N log N) với k lớn (sort)
- `nlargest(k, iterable)`: tương tự

**Max-heap pattern:** Negate values: push `-val`, pop và negate lại. Standard Python CP pattern.

**Deep Dive Code: Max-Heap Pattern**
Python KHÔNG CÓ Max-Heap. Trick chuẩn nhất trong CP là nhân dữ liệu với `-1` khi push, và nhân `-1` lại khi pop.
```python
import heapq

arr = [3, 1, 4, 1, 5, 9]

# 1. Biến mảng O(N) thành Min-Heap
heapq.heapify(arr) 

# 2. Xây dựng Max-Heap từ đầu
max_h = []
for val in [3, 1, 4, 1, 5, 9]:
    heapq.heappush(max_h, -val)

# Pop phần tử lớn nhất:
largest = -heapq.heappop(max_h) # 9
```

**Tuple comparison:** Python so sánh tuples lexicographically từ trái sang phải. `(priority, data)` → sort theo priority trước, ties theo data. Nếu data không comparable (ví dụ list), thêm counter: `(priority, counter, data)`.

**Deep Dive Code: Lưu Tuple (Object phức tạp)**
```python
import heapq
import itertools

pq = []
counter = itertools.count()

# Push các task với độ ưu tiên
# Nếu độ ưu tiên bằng nhau, task nào vào trước (counter nhỏ hơn) sẽ ra trước
def add_task(task_name, priority):
    count = next(counter)
    # Min-heap, muốn priority cao ra trước thì dùng số âm
    heapq.heappush(pq, (-priority, count, task_name))

add_task("Eat", 5)
add_task("Code", 10)
add_task("Sleep", 5)

print(heapq.heappop(pq)[2]) # Output: Code
print(heapq.heappop(pq)[2]) # Output: Eat
```

---


### 🧠 LÝ THUYẾT BỔ SUNG CHUYÊN SÂU (Lazy Deletion & Top-K)
**1. Top-K Elements Optimization**
Thay vì đẩy toàn bộ N phần tử vào Heap ($O(N \log N)$), nếu chỉ cần tìm K phần tử lớn nhất:
- Duy trì một Min-Heap có kích thước **chính xác là K**.
- Mỗi phần tử mới, nếu lớn hơn `heap[0]`, ta `heappushpop()`.
- Độ phức tạp giảm xuống $O(N \log K)$. Rất hiệu quả khi $K \ll N$.

**2. Lazy Deletion (Xóa lười biếng)**
Python `heapq` không cho phép xóa phần tử ở giữa Heap (Xóa $O(N)$ rất chậm).
**Giải pháp chuẩn CP:** Xóa lười biếng.
- Lưu tần suất các phần tử cần xóa vào một Hash Map (Dict). `deleted_count[x] += 1`.
- Ở mỗi vòng lặp lấy phần tử ra: `while heap and deleted_count[heap[0]] > 0:` -> Pop nó ra và trừ tần suất.
- Không cần xóa ngay lúc ra lệnh, cứ để nó trôi nổi trong Heap cho tới khi nổi lên mặt nước mới vớt bỏ.


---
### Hành động cụ thể:
Làm 10 bài CF 1000–1300 tag "greedy" yêu cầu priority queue. Pattern thường gặp: "chọn minimum/maximum liên tục".

### Mốc kiểm tra:
Implement từ đầu: heappush, heappop, heapify (dùng heapq module nhưng biết internals). Giải 3 bài priority queue CF 1200–1400 trong 1 giờ.


---
## 🎯 BÀI TẬP THỰC HÀNH (Tuyển tập tinh hoa)
> **Cách học:** Cứ thấy bài toán có mùi "Sau mỗi bước, lấy ra thằng to nhất/nhỏ nhất rồi cập nhật lại", nghĩ ngay tới Heap.

1. **[CF 1526C1] Potions (Easy Version)** (Greedy + Min Heap CỰC HAY) - https://codeforces.com/problemset/problem/1526/C1
2. **[CF 1526C2] Potions (Hard Version)** (Giống bài trên nhưng N=2x10^5) - https://codeforces.com/problemset/problem/1526/C2
3. **[CF 1140C] Playlist** (Heap + Sort) - https://codeforces.com/problemset/problem/1140/C
4. **[CF 1353D] Constructing the Array** (Max Heap với Tuple) - https://codeforces.com/problemset/problem/1353/D
5. **[CF 854C] Planning** (Greedy + Heap) - https://codeforces.com/problemset/problem/854/C
6. **[CSES 1630] Tasks and Deadlines** (Greedy / Heap) - https://cses.fi/problemset/task/1630
7. **[CF 1106D] Lunar New Year and a Wander** (BFS bằng Priority Queue) - https://codeforces.com/problemset/problem/1106/D
8. **[CF 1353F] Decreasing Heights** (Heap / Greedy) - https://codeforces.com/problemset/problem/1353/F
9. **[CF 1520E] Arranging The Sheep** (Greedy / Math) - https://codeforces.com/problemset/problem/1520/E
10. **[CF 1380C] Create The Teams** (Greedy / Sort / Heap) - https://codeforces.com/problemset/problem/1380/C
11. **[CF 1397A] Juggling Letters** (Heap character count) - https://codeforces.com/problemset/problem/1397/A
12. **[LeetCode 23] Merge k Sorted Lists** (Kinh điển Heap) - https://leetcode.com/problems/merge-k-sorted-lists/
13. **[LeetCode 215] Kth Largest Element in an Array** (Top-K pattern) - https://leetcode.com/problems/kth-largest-element-in-an-array/
14. **[CF 3D] Least Cost Bracket Sequence** (Hard Greedy + Heap) - https://codeforces.com/problemset/problem/3/D
15. **[CSES 1164] Room Allocation** (Sweep line + Min Heap) - https://cses.fi/problemset/task/1164
