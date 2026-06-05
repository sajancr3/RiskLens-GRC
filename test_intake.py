# test_intake.py

from intake.universal_intake import normalize_input

sample = """
Multiple contractors still have active accounts
after leaving the company.
No quarterly access review is performed.
"""

result = normalize_input(sample)

print(result)