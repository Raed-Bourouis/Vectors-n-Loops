from pathlib import Path


def test_expected_directories_exist() -> None:
    root = Path(__file__).resolve().parents[1]
    expected_dirs = [
        "data/raw",
        "data/processed",
        "notebooks",
        "src/vectors_n_loops/algorithms/supervised",
        "src/vectors_n_loops/algorithms/unsupervised",
        "src/vectors_n_loops/core",
        "src/vectors_n_loops/utils",
    ]
    for rel_path in expected_dirs:
        assert (root / rel_path).is_dir()
