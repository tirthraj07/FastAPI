import os
import tomllib
from copy import deepcopy
from dotenv import load_dotenv

# Load .env into environment
load_dotenv()

BASE_DIR = os.path.join(os.getcwd(), "src", "resources")
DEFAULT_CONFIG_FILE = "app-config.toml"
DEFAULT_CONFIG_PATH = os.path.join(BASE_DIR, DEFAULT_CONFIG_FILE)

def load_toml(path: str) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)

def substitute_env(value):
    if isinstance(value, str) and value.startswith("${") and value.endswith("}"):
        env_name = value[2:-1]
        return os.getenv(env_name)
    return value

def deep_substitute(obj):
    if isinstance(obj, dict):
        return {k: deep_substitute(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [deep_substitute(v) for v in obj]
    else:
        return substitute_env(obj)

def deep_merge(base: dict, extra: dict) -> dict:
    merged = deepcopy(base)
    for key, value in extra.items():
        if (
            key in merged
            and isinstance(merged[key], dict)
            and isinstance(value, dict)
        ):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged

def load_app_config():
    config = load_toml(DEFAULT_CONFIG_PATH)

    profiles = config.get("include-profiles", [])

    for profile in profiles:
        profile_file = f"app-{profile}-config.toml"
        profile_path = os.path.join(BASE_DIR, profile_file)

        if not os.path.exists(profile_path):
            raise FileNotFoundError(f"Profile config not found: {profile_path}")

        profile_data = load_toml(profile_path)
        config = deep_merge(config, profile_data)

    config = deep_substitute(config)

    return config

app_config = load_app_config()
