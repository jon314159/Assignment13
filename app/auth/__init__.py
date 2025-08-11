import importlib, sys
sys.modules.setdefault("app.auth.redis", importlib.import_module("app.auth.redis_client"))