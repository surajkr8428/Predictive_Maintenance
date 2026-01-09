import os


def test_files_exist():
    base = os.path.dirname(os.path.dirname(__file__))
    assert os.path.exists(os.path.join(base, "notebooks", "final_predictive_maintenance.ipynb"))
    assert os.path.exists(os.path.join(base, "data", "engine_data.csv"))
