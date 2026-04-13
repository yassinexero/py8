import sys
import importlib
from typing import Union


REQUIRED: list[dict[str, str]] = [
    {
        'import_name': 'pandas',
        'package_name': 'pandas',
        'description': 'Data manipulation ready',
    },
    {
        'import_name': 'numpy',
        'package_name': 'numpy',
        'description': 'Numerical computation ready',
    },
    {
        'import_name': 'matplotlib',
        'package_name': 'matplotlib',
        'description': 'Visualization ready',
    },
]


def get_version(import_name: str) -> Union[str, None]:
    try:
        mod = importlib.import_module(import_name)
        return getattr(mod, '__version__', 'unknown')
    except ImportError:
        return None


def check_dependencies() -> dict[str, bool]:
    print("Checking dependencies:")
    status: dict[str, bool] = {}
    missing: list[str] = []

    for dep in REQUIRED:
        version = get_version(dep['import_name'])
        if version is not None:
            print(
                f"[OK] {dep['package_name']} ({version})"
                f" - {dep['description']}"
            )
            status[dep['import_name']] = True
        else:
            print(f"[MISSING] {dep['package_name']} - not installed")
            status[dep['import_name']] = False
            missing.append(dep['package_name'])

    if missing:
        print()
        print("Some dependencies are missing. Install them:")
        print()
        print("  Using pip:")
        print("    pip install -r requirements.txt")
        print()
        print("  Using Poetry:")
        print("    poetry install")
        print("    poetry run python loading.py")

    return status


def show_package_manager_comparison() -> None:
    print()
    print("Dependency manager comparison:")
    print()
    print("  pip (requirements.txt):")
    print("    - Ships with Python, no extra install needed")
    print("    - Flat list of packages + pinned versions")
    print("    - No built-in lock-file for sub-dependencies")
    print()
    print("  Poetry (pyproject.toml):")
    print("    - Modern tool: resolves & locks full dep tree")
    print("    - Separates dev vs runtime dependencies")
    print("    - Manages the venv for you automatically")


def run_analysis() -> None:
    import numpy as np          # noqa: E402
    import pandas as pd         # noqa: E402
    import matplotlib.pyplot as plt  # noqa: E402

    print()
    print("Analyzing Matrix data...")

    data = np.random.randn(1000)

    print(f"Processing {len(data)} data points...")

    df = pd.DataFrame(data, columns=["values"])

    print("Generating visualization...")
    df["values"].hist(bins=30)

    plt.title("Matrix Data Distribution")
    plt.savefig("matrix_analysis.png")

    print()
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print()

    status = check_dependencies()
    show_package_manager_comparison()

    all_ok = all(status.values())
    if not all_ok:
        print()
        print("Cannot run analysis: missing dependencies.")
        sys.exit(1)

    run_analysis()


if __name__ == '__main__':
    main()
