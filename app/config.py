import os 


def get_required(name):
    value = os.getenv(name)
    if value is None or value == "":
        raise RuntimeError(f"{name} is not set")
    return value

DATABASE_URL = get_required("DATABASE_URL")
JWT_SECRET = get_required("JWT_SECRET")

    