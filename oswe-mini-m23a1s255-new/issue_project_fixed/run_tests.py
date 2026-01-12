"""Simple test runner for the fixed project"""
import importlib.util


def run_test_file(path: str) -> bool:
    spec = importlib.util.spec_from_file_location("test_module", path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)  # type: ignore[attr-defined]
        return True
    except Exception as exc:
        print(f"Test file {path} raised: {exc}")
        return False


def main() -> None:
    print("Running fixed-project tests (expected to PASS)")
    ok = run_test_file("tests/test_main.py")
    if ok:
        print("All fixed-project tests completed (see above for details)")
    else:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
