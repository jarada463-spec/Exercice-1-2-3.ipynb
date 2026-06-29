# %%

# 5
def convert_to_titlecase(s):
    print(s.upper())



# %%

# 7
def add_ends(numbers):
    if not numbers:
        return None
    return numbers[0] + numbers[-1]



# 8
def mask_credit_card(card_number):
    card_str = str(card_number)
    if len(card_str) <= 4:
        return card_str
    return "*" * (len(card_str) - 4) + card_str[-4:]


# 9
def is_pronic(n):
    if n < 0:
        return False
    i = 0
    while i * (i + 1) <= n:
        if i * (i + 1) == n:
            return True
        i += 1
    return False



# 10
def can_type(keys, word):
    for char in word:
        if char not in keys:
            return False
    return True



# 11
def to_spongecase(text):
    result = ""
    toggle = 0

    for char in text:
        if char.isalpha():
            if toggle == 0:
                result += char.lower()
            else:
                result += char.upper()
            toggle = 1 - toggle
        else:
            result += char

    return result



# 12
def is_disarium_number(num):
    digits = str(num)
    total = 0
    for i, d in enumerate(digits, start=1):
        total += int(d) ** i
    return total == num



# 1

def can_enter_club(age):
    return age >= 21



# 2
def pass_fail(score):
    if score > 50:
        return "Réussi"
    else:
        return "Échec"


# %%
# 3
def is_divisible_by_five(n):
    return n % 5 == 0



# 4
def replace_smiley(text):
    return text.replace(":)", "😊")



# 13
def ginortS(s):
    lower = []
    upper = []
    odd = []
    even = []

    for char in s:
        if char.islower():
            lower.append(char)
        elif char.isupper():
            upper.append(char)
        elif char.isdigit():
            if int(char) % 2 == 1:
                odd.append(char)
            else:
                even.append(char)

    return "".join(sorted(lower) + sorted(upper) + sorted(odd) + sorted(even))



# 14
def move_zeroes_to_end(n):
    s = str(n)
    non_zero = [c for c in s if c != '0']
    zeros = [c for c in s if c == '0']
    return int("".join(non_zero + zeros))



# 15
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1



# 16
import datetime


def is_friday_13(month, year):
    date = datetime.date(year, month, 13)
    return date.weekday() == 4



# 17
def harmonic_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += 1 / i
    return round(total, 2)



# 18
def is_composite(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return True

    return False


# %%
# 19
def is_in_range(n, start, end):
    return start <= n <= end


# %%
# 20
def count_unique_emails(emails):
    return len(set(emails))


# %%
# 26
def is_greater_than_five(n):
    return n > 5


# %%
# 27
def compare_versions(version1, version2):
    v1 = int(version1)
    v2 = int(version2)

    if v1 < v2:
        return -1
    elif v1 > v2:
        return 1
    else:
        return 0


# %%
# 28

def odd_even(num):
    if num % 2 == 0:
        return "pair"
    else:
        return "impair"


# %%
# 29
def eligible_to_vote(age):
    return age >= 18


# %%
# 30
def double_number(n):
    return n * 2


# %%
# 31
def find_square(n):
    return n * n


# %%
# 21
def calculate_clock_interval(face1, face2):
    diff = abs(face1 - face2)
    return min(diff, 12 - diff)


# %%
# 22
def replace_vowels(string, char):
    vowels = "aeiouAEIOU"
    result = ""
    for c in string:
        if c in vowels:
            result += char
        else:
            result += c
    return result


# %%
# 23
def sum_of_odds(numbers):
    total = 0
    for n in numbers:
        if n % 2 != 0:
            total += n
    return total

# %%

