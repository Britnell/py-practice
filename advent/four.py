import re 

test="""ecl:gry pid:860033327 eyr:2020 hcl:#fffffd
byr:1937 iyr:2017 cid:147 hgt:183cm

iyr:2013 ecl:amb cid:350 eyr:2023 pid:028048884
hcl:#cfa07d byr:1929

hcl:#ae17e1 iyr:2013
eyr:2024
ecl:brn pid:760753108 byr:1931
hgt:179cm

hcl:#cfa07d eyr:2025 pid:166559648
iyr:2011 ecl:brn hgt:59in
"""

with open("advent/four.txt", "r", encoding="utf-8") as file:
    text = file.read()

list = text.strip().split('\n\n')

expected = ['byr','iyr','eyr','hgt','hcl','ecl','pid','cid']

def hasAll(testlist):
    valid = all( k in testlist for k in expected )
    return valid

def isElf(test):
    exp = expected.copy()
    exp.remove('cid')
    valid = all( k in test for k in exp )
    return valid


total = 0

for line in list:
    pairs = line.split()
    entries = [pair.split(':') for pair in pairs ]
    print('\nELF\n')
    print(entries)

    valid = []

    for entry in entries:
        key = entry[0]
        val = entry[1]
        if key.endswith('yr'):
            year =  int(val)
            if key == 'byr' and year >=1920 and year <= 2002:
                valid.append(key)
            if key == 'iyr' and year >=2010 and year <= 2020:
                valid.append(key)
            if key == 'eyr' and year >=2020 and year <= 2030:
                valid.append(key)

        elif key == 'hgt':
            v = re.fullmatch(r'(\d+)(cm|in)',val)
            if not v:
                continue
            h = int(val[:-2])
            unit = val[-2:]
            if unit == 'cm':
                if h >= 150 and h <= 193:
                    valid.append(key)
            else:
                if h <= 59 and h <= 76:
                    valid.append(key)
        
        elif key == 'hcl':
            hex = re.fullmatch(r'#[0-9a-f]{6}',val)
            if hex:
                valid.append(key)
        
        elif key == 'ecl':
            if val in ['amb','blu','brn','gry','grn','hzl','oth']:
                valid.append(key)

        elif key == 'pid':
            no = re.fullmatch(r'[0-9]{9}',val)
            if no:
                valid.append(key)
    v = isElf(valid)
    print(valid)
    print(v)
    if v:
        total += 1 

print('t', total)
