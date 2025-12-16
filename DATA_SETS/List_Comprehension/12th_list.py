""""1) If–Else List Comprehension

→ 1–20 numbers
→ Even → "OK"
→ Odd → "NO"""
result = ["OK" if i % 2 == 0 else "NO" for i in range (1, 21)]
print(result)