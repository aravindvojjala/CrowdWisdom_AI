import json

FILE = "memory/memory.json"

def save_learning(query, output):
    data = {"query": query, "output": output}

    try:
        with open(FILE, "a") as f:
            f.write(json.dumps(data) + "\n")
    except:
        pass