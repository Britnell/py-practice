test="""
BFFFBBFRRR
FFFBBBFRRR
BBFFBBFRLL
"""


lines = test.strip().split('\n')

def readbin(st):
    n = 0
    for bit in st:
        n = (n<<1) | int(bit)
    return n 

print(lines)

for line in lines:
    row = line[:-3]
    seat = line[-3:]
    print(row, seat)
    #row = row.replace('F','0').replace('B','1')
    row = row.translate(str.maketrans('FB','01'))
    print(row)
    bin = readbin(row)
    print(bin)

