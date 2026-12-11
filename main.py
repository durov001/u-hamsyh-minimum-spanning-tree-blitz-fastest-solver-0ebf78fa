import os

def main():
    name = os.listdir('/input')[0]
    out = '/output/' + name[:-2] + 'out'
    nums = list(map(int, open('/input/' + name, 'rb').read().split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        open(out, 'w').write('0\n')
        return
    if m == 0:
        open(out, 'w').write('-1\n')
        return
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    parent = list(range(n))
    size = [1] * n
    p = parent
    s = size
    total = 0
    count = 0
    need = n - 1
    for w, u, v in edges:
        x = u
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        ru = x
        x = v
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        rv = x
        if ru != rv:
            if s[ru] < s[rv]:
                ru, rv = rv, ru
            p[rv] = ru
            s[ru] += s[rv]
            total += w
            count += 1
            if count == need:
                break
    open(out, 'w').write(str(total) + '\n' if count == need else '-1\n')

main()
