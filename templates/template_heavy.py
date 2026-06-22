import sys
import threading

def solve():
    input = sys.stdin.readline
    write = sys.stdout.write
    
    # YOUR CODE HERE
    
def main():
    # Setup for deep recursion (hiếm khi dùng, chỉ khi bắt buộc cần đệ quy sâu)
    sys.setrecursionlimit(10**6)
    threading.stack_size(64 * 1024 * 1024) # 64MB stack
    thread = threading.Thread(target=solve)
    thread.start()
    thread.join()

if __name__ == '__main__':
    main()
