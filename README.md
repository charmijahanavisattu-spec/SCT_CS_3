# 🔑 Password Strength Checker (Python)

A Python tool to check the **strength of passwords** based on length, character variety, and estimated entropy.  
It provides a **score (0–10)**, strength labels (Very Weak → Very Strong), and **suggestions** to improve the password.  
Optionally, you can save results to a CSV file.

---

## 📌 Features

- Checks password strength using these criteria:
  - ✅ Length (more points for longer passwords)
  - ✅ Uppercase letters
  - ✅ Lowercase letters
  - ✅ Numbers
  - ✅ Special characters
  - ✅ Estimated entropy (bonus points)
- Strength score (0–10) and strength labels.
- Suggestions for improvement.
- Optionally hides your password while typing (`getpass`).
- Can save results into a CSV file with timestamp and masked password.
