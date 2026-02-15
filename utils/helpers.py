import uuid

def unique_name(prefix="test"):
    return f"{prefix}_{uuid.uuid4().hex[:8]}"