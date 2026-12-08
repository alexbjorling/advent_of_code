word = "bvkfpthd"
start = 1392
length = 16

n = 1
while len(word) < start + length + 1:
    word = word + word[n - 1 : 2 * n - 1][::-1]
    n += 1

password = word[start - 1 : start - 1 + length]
assert password == "dfkhtpfbdhtpvkpf"
