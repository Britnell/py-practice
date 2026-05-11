import re
from schema import Schema, And, Use, Optional

test = """ecl:gry pid:860033327 eyr:2020 hcl:#fffffd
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

passport_schema = Schema(
    {
        "byr": And(str, lambda y: 1920 <= int(y) <= 2002),
        "iyr": And(str, lambda y: 2010 <= int(y) <= 2020),
        "eyr": And(str, lambda y: 2020 <= int(y) <= 2030),
        "hgt": And(
            str,
            lambda s: (
                (s.endswith("cm") and 150 <= int(s[:-2]) <= 193)
                or (s.endswith("in") and 59 <= int(s[:-2]) <= 76)
            ),
        ),
        "hcl": And(str, lambda s: re.fullmatch(r"#[0-9a-f]{6}", s) is not None),
        "ecl": And(
            str, lambda s: s in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]
        ),
        "pid": And(str, lambda s: re.fullmatch(r"[0-9]{9}", s) is not None),
        Optional("cid"): str,
    }
)

total = 0
for block in text.strip().split("\n\n"):
    pairs = block.split()
    d = dict(pair.split(":") for pair in pairs)
    try:
        passport_schema.validate(d)
        total += 1
    except Exception:
        pass

print("t", total)
