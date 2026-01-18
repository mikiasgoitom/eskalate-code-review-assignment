# Notes

## Task 1 Assumptions
**Missing Keys:** The implementation defaults missing `"amount"` keys to `0`. This assumes that an order without an explicit amount should be counted as a $0.00 value order (lowering the average), rather than being discarded as corrupted data.



## Task 2: Email Regex Logic
**Regex:** I replaced the naive substring check (`"@" in email`) with specific pattern matching using `re.compile(r"^\S+@\S+\.\S+$")`; however, this is not a comprehensive validation and may still allow some invalid email formats. For example, mikias.goitom@a2sv....com would pass this regex but is not a valid email address. A more robust solution would involve using a dedicated email validation library.


## Task 3 Data Handling
**String Coercion:** I implemented a `try-except` block to cast inputs to `float`. This assumes that numeric strings (e.g., `"42.5"`) appearing in the data list are valid measurements that *should* be processed, rather than being treated as type errors.