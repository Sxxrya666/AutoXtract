import orjson

def read_config():
    with open('config.json', 'rb') as f:
        CONFIG_OPTIONS = orjson.loads(f.read())