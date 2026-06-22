import sys

def solve():
    # Fastest I/O: Dùng khi N > 2x10^5
    input_data = sys.stdin.buffer.read().split()
    if not input_data:
        return
        
    iterator = iter(input_data)
    
    def next_int():
        return int(next(iterator))
        
    def next_str():
        return next(iterator).decode('ascii')
        
    write = sys.stdout.write
    
    # YOUR CODE HERE
    # Ví dụ:
    # n = next_int()
    # arr = [next_int() for _ in range(n)]

if __name__ == '__main__':
    solve()
