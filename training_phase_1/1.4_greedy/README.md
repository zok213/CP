# Chủ Đề 1.4 — Greedy: Nhận Diện và Prove

**Tại sao greedy khó hơn tưởng:**
Greedy algorithms thoạt nhìn "obviously correct" nhưng thực ra có thể sai. Nhiều bài CF 1200–1400 là "bài greedy nhưng greedy sai dễ nghĩ đến, greedy đúng khó nhận ra". Kỹ năng quan trọng không phải là "implement greedy" (trivial) mà là "prove greedy đúng" (khó).

### Hai cách prove greedy:

**Exchange Argument:** Giả sử solution optimal S*không follow greedy choice G. Chỉ ra rằng có thể transform S* thành S' = S*với G được áp dụng, và S' không tệ hơn S* (hoặc tốt hơn). Lặp lại → greedy solution không tệ hơn optimal → greedy optimal.

Ví dụ: "Sắp xếp jobs theo deadline để minimize lateness" — nếu S* không sort theo deadline, có cặp jobs i, j với deadline_i < deadline_j nhưng j scheduled trước i. Swap i, j → total lateness không tăng (provably). Lặp cho tất cả inversions → đạt sorted solution.

**Greedy Stays Ahead:** Chứng minh bằng induction rằng sau k steps, greedy solution "at least as good" as bất kỳ solution nào. Khó hơn exchange argument nhưng đôi khi cần.

### Pattern nhận dạng greedy:
Keywords trong đề: "minimize total cost", "maximize items taken", "earliest deadline first", "choose at each step" — có thể là greedy. Nhưng phải prove trước khi commit.

Red flags greedy sai: bài có subproblems phụ thuộc nhau phức tạp (→ DP thay vì greedy), bài có constraints làm greedy choice ở step này affect future choices theo cách không predictable.

**Deep Dive Code: Bài toán Chọn Đoạn (Interval Scheduling)**
**Đề bài:** Cho `N` sự kiện có thời gian `[start, end]`. Chọn được tối đa bao nhiêu sự kiện mà không bị chồng chéo?
**Greedy đúng:** Luôn chọn sự kiện có `end` kết thúc sớm nhất. (Chứ không phải `start` sớm nhất hay `duration` ngắn nhất).

```python
events = [[1, 3], [2, 5], [4, 6], [6, 8]]

# Sort theo thời gian kết thúc
events.sort(key=lambda x: x[1])

count = 0
last_end_time = -1

for start, end in events:
    if start >= last_end_time:
        count += 1
        last_end_time = end

print(count) # Output: 3 (Chọn [1,3], [4,6], [6,8])
```

---


### 🧠 LÝ THUYẾT BỔ SUNG CHUYÊN SÂU (Matroid & Huffman)
**1. Tại sao tham lam lại đúng? (Matroid Theory)**
Trong toán học, một bài toán có thể giải bằng Tham lam nếu nó có cấu trúc của một **Matroid** (tập hợp các tập con độc lập thỏa mãn tính chất trao đổi). Dù không cần chứng minh Matroid trong contest, nhưng hiểu rằng Tham lam chỉ áp dụng khi "Lựa chọn tốt nhất ở thời điểm hiện tại KHÔNG chặn các lựa chọn tương lai".

**2. Bài toán Knapsack phân số (Fractional Knapsack)**
- Cái ba lô 0/1 (Không được chia nhỏ đồ vật): BẮT BUỘC dùng Quy hoạch động (DP). Tham lam luôn sai.
- Knapsack phân số (Được bẻ nhỏ vật ra để lấy một phần): Tham lam THEO TỈ LỆ. Sắp xếp đồ vật theo `Value/Weight` giảm dần và lấy nhiều nhất có thể.

**3. Huffman Coding**
Tạo cây nhị phân tối ưu cho việc mã hóa ký tự sao cho số bit dùng là ít nhất. Tham lam bằng cách luôn gộp 2 node có trọng số thấp nhất lại (Sử dụng Priority Queue Min-Heap).


---
### Hành động cụ thể:
Làm 15 bài CF 900–1300 tag "greedy". Với mỗi bài, trước khi code: viết ra exchange argument tại sao greedy đúng. Nếu không viết được → implement brute force trước, stress test greedy so với brute force.

### Mốc kiểm tra:
Làm 5 bài CF 1100–1300 không nhìn tag. Với bài nào đúng là greedy: implement đúng và viết được proof ngắn. Với bài nào thực ra là DP: nhận ra và chuyển sang DP approach.


---
## 🎯 BÀI TẬP THỰC HÀNH (Tuyển tập tinh hoa)
> **Cách học:** Trước khi gõ code, hãy tự hỏi: "Mình có chứng minh được tại sao cách chọn này luôn cho kết quả tốt nhất không?"

1. **[CF 16B] Burglar and Matches** (Greedy sorting) - https://codeforces.com/problemset/problem/16/B
2. **[CF 996A] Hit the Lottery** (Greedy chia kẹo) - https://codeforces.com/problemset/problem/996/A
3. **[CSES 1629] Movie Festival** (Interval Scheduling kinh điển) - https://cses.fi/problemset/task/1629
4. **[CF 489C] Given Length and Sum of Digits...** (Greedy build string) - https://codeforces.com/problemset/problem/489/C
5. **[CF 1328A] Divisibility Problem** (Math/Greedy) - https://codeforces.com/problemset/problem/1328/A
6. **[CF 1374B] Multiply by 2, divide by 6** - https://codeforces.com/problemset/problem/1374/B
7. **[CF 339A] Helpful Maths** (Sort) - https://codeforces.com/problemset/problem/339/A
8. **[CF 134A] Average Numbers** - https://codeforces.com/problemset/problem/134/A
9. **[CF 617A] Elephant** (Greedy toán học) - https://codeforces.com/problemset/problem/617/A
10. **[CF 546A] Soldier and Bananas** - https://codeforces.com/problemset/problem/546/A
11. **[CF 467A] George and Accommodation** - https://codeforces.com/problemset/problem/467/A
12. **[CSES 1071] Number Spiral** (Logic greedy math) - https://cses.fi/problemset/task/1071
13. **[CF 122A] Lucky Division** (Greedy checking) - https://codeforces.com/problemset/problem/122/A
14. **[CF 158A] Next Round** - https://codeforces.com/problemset/problem/158/A
15. **[CF 58A] Chat room** (Greedy string match) - https://codeforces.com/problemset/problem/58/A
