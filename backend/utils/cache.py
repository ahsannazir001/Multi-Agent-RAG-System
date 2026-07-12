import hashlib
import json
import os

CACHE = {}
CACHE_DIR = "backend/data/cache"
os.makedirs(CACHE_DIR, exist_ok=True)


def generate_key(*args):
    raw = "-".join(map(str, args))
    return hashlib.md5(raw.encode()).hexdigest()


def get_from_cache(key):
    if key in CACHE:
        print("Memory cache hit")
        return CACHE[key]

    file_path = os.path.join(CACHE_DIR, key + ".json")

    if os.path.exists(file_path):
        print("File cache hit")
        with open(file_path, "r", encoding="utf-8") as f:
            raw = f.read()

        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            data = raw

        CACHE[key] = data
        return data

    return None


def save_to_cache(key, value):
    CACHE[key] = value

    file_path = os.path.join(CACHE_DIR, key + ".json")

    with open(file_path, "w", encoding="utf-8") as f:
        try:
            json.dump(value, f, ensure_ascii=False)
        except TypeError:
            f.write(str(value))

    print("Cache saved")
