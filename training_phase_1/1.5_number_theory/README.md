# Chủ Đề 1.5 — Number Theory Cơ Bản: Sieve, GCD, Modular Arithmetic

**Tại sao cần học sớm:**
Number theory xuất hiện trong ~25% bài CF, thường là prerequisite cho bài DP/combinatorics/math phức tạp hơn. Sieve và GCD là hai tools dùng nhiều nhất.

### GCD/LCM — Tận Dụng Tối Đa Python Built-ins:
`math.gcd(a, b)` là C implementation của Euclidean algorithm. O(log min(a,b)). Trong Python 3.9+, hỗ trợ variadic: `math.gcd(a, b, c)` = gcd của tất cả. `math.lcm(a, b)` (Python 3.9+), variadic trong Python 3.12+.

GCD của array: `functools.reduce(math.gcd, arr)`. Một dòng, C-backed trong CPython 3.9+ (reduce là Python nhưng gcd là C).
Tính chất cần nhớ: GCD(a, b) = GCD(b, a%b) = GCD(a-b, b). LCM(a,b) = a*b//GCD(a,b) — chia trước để tránh overflow (dù Python không overflow int, thói quen tốt).

**Deep Dive Code: GCD/LCM với Python**
```python
import math
import functools

a, b, c = 12, 18, 24
# Python 3.9+ hỗ trợ truyền vô hạn tham số
print(math.gcd(a, b, c)) # Nhanh ở C-level

arr = [12, 18, 24]
# Dùng reduce cho mảng
arr_gcd = functools.reduce(math.gcd, arr) 
```

### Sieve of Eratosthenes — Tối Ưu Cho Python:
Standard sieve với `bytearray` thay vì `list[bool]`:
- `bytearray(n+1)`: 1 byte/element, total ~10MB cho N=10⁷
- `list[bool](n+1)`: 28 bytes/element (Python object overhead), total ~280MB cho N=10⁷
- Slice assignment `is_prime[i*i::i] = bytearray(len(...))`: execute trong C, không có Python loop

Tại sao bắt đầu từ `i*i` thay vì `2*i`: mọi composite `j < i²` đã bị đánh dấu bởi prime `p < i` (vì `j = p*k` với `k > 1` và `p < i`). Starting từ `i*i` loại bỏ redundant work.
Sieve complexity: O(N log log N). Constant factor nhỏ vì slice assignment là C-memset-like.

**Deep Dive Code: C-backed Sieve (Cực Nhanh)**
```python
def get_primes(n):
    if n < 2: return []
    
    # Dùng bytearray thay vì [True] * (n + 1)
    is_prime = bytearray(b'\x01' * (n + 1))
    is_prime[0] = is_prime[1] = 0
    
    # Chỉ cần chạy tới căn N
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            # Slice assignment: Thay vì vòng lặp for j in range(i*i, n+1, i)
            # is_prime[i*i::i] chạy trong C nên nhanh như chớp
            is_prime[i*i : n+1 : i] = bytearray(b'\x00' * len(is_prime[i*i : n+1 : i]))
            
    return [i for i, p in enumerate(is_prime) if p]
```

**Segmented Sieve** (cho N > 10⁷): Chia range thành segments size √N. Precompute primes đến √N bằng standard sieve. Cho mỗi segment, đánh dấu composites bằng primes đã biết. Memory: O(√N) thay vì O(N). Cần khi N > 10⁷ và memory limit tight.

### Modular Arithmetic — Rules Không Ngoại Lệ:
`pow(a, b, mod)` là C implementation của binary exponentiation, O(log b). **Luôn dùng cái này**, không bao giờ tự viết.

Tại sao `(a*b) % mod` có thể wrong: với Python int, không overflow, nên OK. Nhưng nếu a, b ~ 10⁹ thì a*b ~ 10¹⁸ — Python xử lý được nhưng chậm hơn 64-bit int. Không phải vấn đề lớn trong Python, nhưng biết để avoid trong C/C++.

Modular inverse:
- Với mod là prime: `pow(a, mod-2, mod)` (Fermat's little theorem)
- Với mod không phải prime: Extended Euclidean Algorithm
- Precompute factorials + inverse factorials một lần để answer C(n,k) mod p trong O(1)

**Deep Dive Code: Modular Inverse (Nghịch đảo Modulo)**
```python
MOD = 10**9 + 7

# Nếu MOD là số nguyên tố (Fermat's Little Theorem):
# (1 / a) % MOD  <=>  (a^(MOD-2)) % MOD
a = 5
inv_a = pow(a, MOD - 2, MOD)

# Công thức chia có dư: (X / Y) % MOD = (X * inv_Y) % MOD
```

### Linear Sieve và `min_prime_factor`:
Linear sieve: O(N) exact, mỗi composite đánh dấu đúng một lần (bởi smallest prime factor). Output: `min_pf[]` array. Lợi ích: factorize bất kỳ số ≤ N trong O(log N) bằng cách lần theo `min_pf`.
Khi nào dùng linear sieve thay vì standard sieve: khi bài cần factorization của nhiều số (không chỉ check prime/composite).

---


### 🧠 LÝ THUYẾT BỔ SUNG CHUYÊN SÂU (Phi Hàm Euler & Ma trận)
**1. Euler's Totient Function (Phi hàm Euler - $\phi(N)$)**
- Đếm số lượng các số nhỏ hơn N và nguyên tố cùng nhau với N.
- Nếu phân tích $N = p_1^{a_1} 	imes p_2^{a_2} ...$ thì $\phi(N) = N 	imes (1 - rac{1}{p_1}) 	imes (1 - rac{1}{p_2}) ...$
- Tích hợp tính Phi vào hàm Sàng nguyên tố: Có thể tính mảng `phi[1...N]` trong độ phức tạp $O(N \log \log N)$.

**2. Fast Matrix Exponentiation (Lũy thừa ma trận $O(\log N)$)**
Rất nhiều bài tìm số Fibonacci thứ $10^{18}$ modulo $M$. Không thể tính tuyến tính $O(N)$.
Chuyển bài toán về lũy thừa ma trận:
$egin{pmatrix} F_n \ F_{n-1} \end{pmatrix} = egin{pmatrix} 1 & 1 \ 1 & 0 \end{pmatrix}^{n-1} egin{pmatrix} F_1 \ F_0 \end{pmatrix}$
Sau đó dùng toán tử nhân ma trận kết hợp Hàm lũy thừa nhị phân.


---
### Hành động cụ thể:
Implement sieve với bytearray, benchmark so với list[bool] — đo cả time và memory. Làm 15 bài CF 900–1300 tag "number theory" + "math". Implement precomputed factorials + modular inverse một lần, dùng trong mọi bài combinatorics từ đây trở đi.

### Mốc kiểm tra:
Implement sieve(N) với bytearray trong 5 phút. Implement modular inverse bằng cả Fermat và Extended Euclidean trong 3 phút mỗi cách. Giải 3 bài CF 1100–1300 math/number theory trong 45 phút.


---
## 🎯 BÀI TẬP THỰC HÀNH (Tuyển tập tinh hoa)
> **Cách học:** Áp dụng Sàng nguyên tố (Sieve) bằng `bytearray` cho các bài đếm/kiểm tra số nguyên tố lớn.

1. **[CF 230B] T-primes** (Sieve kinh điển, kết hợp Binary Search) - https://codeforces.com/problemset/problem/230/B
2. **[CF 26A] Almost Prime** (Sieve modification) - https://codeforces.com/problemset/problem/26/A
3. **[CF 17A] Noldbach problem** (Sieve) - https://codeforces.com/problemset/problem/17/A
4. **[CF 762A] k-th divisor** (Math - Tìm ước số O(sqrt(N))) - https://codeforces.com/problemset/problem/762/A
5. **[CSES 1081] Common Divisors** (GCD trick / Sieve) - https://cses.fi/problemset/task/1081
6. **[CSES 1082] Sum of Divisors** (Math modulo) - https://cses.fi/problemset/task/1082
7. **[CSES 1713] Counting Divisors** (Sieve precomputation) - https://cses.fi/problemset/task/1713
8. **[CSES 1095] Exponentiation** (Modular Arithmetic - Lũy thừa nhị phân `pow()`) - https://cses.fi/problemset/task/1095
9. **[CF 742A] Arpa’s hard exam and Mehrdad’s naive cheat** (Lũy thừa chu kỳ) - https://codeforces.com/problemset/problem/742/A
10. **[CF 577A] Multiplication Table** (Đếm ước) - https://codeforces.com/problemset/problem/577/A
11. **[CF 615D] Multipliers** (Toán học Modulo) - https://codeforces.com/problemset/problem/615/D
12. **[CSES 1096] Exponentiation II (Fermat/Euler)** - https://cses.fi/problemset/task/1096
13. **[CF 1A] Theater Square** (Ceil division) - https://codeforces.com/problemset/problem/1/A
14. **[CF 4A] Watermelon** (Modulo parity) - https://codeforces.com/problemset/problem/4/A
15. **[CF 271B] Prime Matrix** (Sieve on matrix) - https://codeforces.com/problemset/problem/271/B
