word = "bvkfpthd"
start = 1392 + 100_000_000_000_000
length = 16

# example data:
#word = "abcde"
#start = 60 + 100000000000000
#length = 8

N0 = len(word)

# string length l after N steps:
# l = N0 + sum_i^N i
# or
# l = N0 + (N**2 + N) / 2
# (l - N0) * 2 = N**2 + N
# N**2 + N + (N0 - l) * 2
#
# p = 1, q = 2 * (N0 - l)
#
# so our position 1e14 + 60 sits in suffix number N,
#
# N = -1/2 +- sqrt( 1/4 + (l - N0)*2 )

import numpy as np
l = start
# the password is contained in suffix N
N = int(np.floor(-1/2 + np.sqrt( 1/4 + (l - N0)*2 ))) + 1
# the length of that suffix is also N, and the suffix backwards
# has the same string sequence as the word over (N+1):2N. this is
# the symmetry we're trying to exploit, found from looking at some
# prints:

# suffixes backwards, note how each backwards suffix of length n is
# the same as the n starting letters of the suffixes following it,
# which is in turn identical to the string produced by the algorithm:
# a
# bc
# cde
# deac
# eacbe
# acbedc
# cbedcca
# bedccaed
# edccaedeb
# dccaedebca
# ccaedebcaec
# caedebcaecde
# aedebcaecdebc
# edebcaecdebcaa

# so make a string that is 2*N long
n = 1
while len(word) < 2*N:
    if n % 1000 == 0:
        print(n)
    suffix = word[n - 1 : 2 * n - 1][::-1]
    word = word + suffix
    n += 1

# then, the suffix containing our password is the second half
# of that string (per the symmetry above)
last_suffix = word[N : 2*N-1][::-1]
last_len = (N0 + ((N-1)**2 + N-1) / 2)
# find the index into the relevant suffix
ind = int(start - last_len) - 1
pw = last_suffix[ind:ind+length]

assert pw == "kfpvdhtpvkbdhtfp"
