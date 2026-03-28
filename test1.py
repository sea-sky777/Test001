import math

def main():

    N, K = map(int, input().split())
    xs = list(map(float, input().split()))
    hx, hy = map(float, input().split())

    if K == N+1:
        start_x, start_y = hx, hy
    else:
        start_x, start_y = xs[K-1], 0.0

    min_x = min(xs)
    max_x = max(xs)
    span = max_x - min_x

    d_start_left = math.hypot(start_x - min_x, start_y)
    d_start_right = math.hypot(start_x - max_x, start_y)

    d_head_left = math.hypot(hx - min_x, hy)
    d_head_right = math.hypot(hx - max_x, hy)

    option1 = d_start_left +span + d_head_right
    option2 = d_start_right + span + d_head_left

    total = min(option1,option2)

    print("{0:.6f}".format(total))

if __name__ == "__main__":
    main()
