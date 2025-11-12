import yaml

def load_configuration(path: str) -> dict:
    with open(path, "r", encoding = "utf-8") as f:
        return yaml.safe_load(f)


credentials = load_configuration("./settings/credentials.yaml")
settings = load_configuration("./settings/settings.yaml")