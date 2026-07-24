import json

# JSON string -> Python dict (json.loads)

json_string = '{"name": "Alice", "age": 25, "hobby": ["reading", "music"]}'

python_dict = json.loads(json_string)
print(python_dict)

# Python dict -> JSON string (json.dumps)
print(json.dumps(python_dict))
