test = """
1-3 a: abcde
1-3 b: cdefg
2-9 c: ccccccccc
"""

with open("advent/two.txt", "r", encoding="utf-8") as file:
    text = file.read()

lines = text.strip().split('\n')

validcount = 0

for line in lines:
    vals = line.split(' ')
    print(line)
    occs = [int(x) for x in vals[0].split('-')]
    min = occs[0]
    max = occs[1]
    letter = vals[1][0]
    pw = vals[2]
    count = 0
    #for char in pw:
    #    if letter == char:
    #        count+=1
    #valid = count >= min and count <= max 
    valid = (pw[min-1] == letter) ^ (pw[max-1] == letter)
    if valid:
        validcount += 1
    print( min, max, letter, pw, count, valid )

print(validcount)
