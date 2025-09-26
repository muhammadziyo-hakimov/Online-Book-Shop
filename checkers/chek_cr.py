import re

def validate_name(name: str) -> bool:
    
    return (
        isinstance(name, str)
        and 2 <= len(name.strip()) <= 50
        and any(ch.isalpha() for ch in name)
        and all(ch.isalpha() or ch in " -'" for ch in name)
    )



def validate_phone(phone: str) -> bool:

    return bool(re.fullmatch(r"\+998\d{9}", phone.strip()))
