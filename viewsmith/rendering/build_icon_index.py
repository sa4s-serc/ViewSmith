"""Lists every node class of the installed mingrammer `diagrams` library (the closed icon vocabulary).
Run with the CodeToDiagram venv's Python. Output: rendering/icon_index.json [{module, cls, provider, group}]"""
import importlib, inspect, json, os, pkgutil, sys
import diagrams
from diagrams import Node
out = []
for m in pkgutil.walk_packages(diagrams.__path__, 'diagrams.'):
    if m.name.count('.') != 2:
        continue
    mod = importlib.import_module(m.name)
    for name, obj in inspect.getmembers(mod, inspect.isclass):
        if issubclass(obj, Node) and obj.__module__ == m.name and not name.startswith('_') and getattr(obj, '_icon', None):
            out.append({'module': m.name, 'cls': name, 'provider': m.name.split('.')[1], 'group': m.name.split('.')[2]})
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'icon_index.json'), 'w'), indent=0)
print(len(out), sorted({o['provider'] for o in out}))
