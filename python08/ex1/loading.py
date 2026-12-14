#!/usr/bin/env python3

import sys
import importlib


PACK: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}


def analysis(seed: int) -> None:
    pd = importlib.import_module("pandas")
    plt = importlib.import_module("matplotlib.pyplot")
    np = importlib.import_module("numpy")
    rng = np.random.default_rng(seed)
    n = 1000
    print(f"Processing {n} data point{'s' if n != 1 else ''}...")
    machines_sizes = rng.integers(low=5, high=51, size=n)
    df = pd.DataFrame({"size_ft": machines_sizes})
    all = df["size_ft"]
    med = all.median()
    print(f"Median machines size: {med}")
    print(f"Machines bigger than average: {(all > med).sum()}")
    print("\nGenerating visualization...")
    plt.hist(df["size_ft"], bins=9, edgecolor="black", color="blue")
    plt.title("Distribution of machines sizes")
    plt.xlabel("Size in ft")
    plt.ylabel("Number of machines")
    plt.savefig("matrix_analysis.png")
    plt.close()
    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


def print_install_help() -> None:
    print("Install missing packages:")
    print("in a virtual environment:")
    print("python3 -m venv example_env")
    print("source example_env/bin/activate # On Unix")
    print("example_env\\Scripts\\activate # On Windows")
    print("pip install -r requirements.txt")
    print("./loading.py")
    print("or")
    print("using poetry:")
    print("poetry install")
    print("poetry run python loading.py")


def check_packages(packages: dict[str, str]) -> bool:
    missing = 0
    for name, desc in packages.items():
        try:
            module = importlib.import_module(name)
            print(f"[OK] {name} ({module.__version__}) - {desc}")
        except ModuleNotFoundError:
            print(f"[MISSING] {name} - is required")
            missing += 1
    return missing == 0


if __name__ == "__main__":

    print("\nLOADING STATUS: Loading programs...")
    print("\nChecking dependencies:")
    if not check_packages(PACK):
        print("\n== PACKAGES MISSING")
        print_install_help()
        sys.exit(1)
    if sys.prefix == sys.base_prefix:
        print("\nRunning in the global environment")
    elif "pypoetry" in sys.prefix:
        print("\nRunning in a Poetry-managed environment")
    else:
        print("\nRunning in a virtual environment")
    print("\nAnalyzing Matrix data...")
    analysis(454)
