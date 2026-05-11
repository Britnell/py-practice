test = """1721
979
366
299
675
1456"""

with open("advent/one.txt", "r", encoding="utf-8") as file:
    text = file.read()

list = text.strip().split('\n')

print(list)

answer = 0

for x in range(len(list)):
    for y in list[x + 1 :]:
        for z in list[x+2:]:

            a = int(list[x])
            b = int(y)
            c = int(z)
            sum = a + b + c 
            print(f"{a}+{b}+{c}={sum}")
            if sum == 2020:
                answer = a * b * c

print(f"answer {answer}")
