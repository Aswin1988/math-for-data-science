from math_lab.catalog import MODULES


def test_module_count():
    assert len(MODULES) == 8
    assert len({module.name for module in MODULES}) == 8


def test_experiment_count():
    experiments = [item for module in MODULES for item in module.experiments]
    assert len(experiments) == 15
    assert len(set(experiments)) == 15


def test_all_modules_have_experiments():
    assert all(module.experiments for module in MODULES)
