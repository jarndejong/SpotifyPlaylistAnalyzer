import yaml

def load_configuration(path="settings.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)


credentials = load_configuration("./settings/credentials.yaml")
settings = load_configuration("./settings/settings.yaml")