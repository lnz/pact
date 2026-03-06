import importlib


def test_core_imports():
    modules = [
        "pact",
        "pact.simple",
        "pact.graphwrapper",
        "pact.balgowrapper",
        "pact.hombase",
        "pact.doctor",
    ]
    for name in modules:
        importlib.import_module(name)
