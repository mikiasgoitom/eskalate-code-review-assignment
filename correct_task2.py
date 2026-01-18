import re

def count_valid_emails(emails: list[str]) -> int:
    # check if emails is empty
    if not emails:
        return 0    
    count = 0

    # regular expression to check valid email format
    email_pattern = re.compile(r"^\S+@\S+\.\S+$")
    
    for email in emails:        
        if isinstance(email, str):
            # remove leading/trailing whitespace
            email = email.strip()
            
            # use the regular expression to validate email format
            if email_pattern.match(email):
                count += 1

    return count


