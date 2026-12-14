import argparse
import random
import sys
import unittest


def collect_tests(suite: unittest.TestSuite, found: list):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            collect_tests(item, found)
        else:
            found.append(item)


def matches_suite(test_case: unittest.TestCase, selected_suite: str) -> bool:
    if selected_suite == "all":
        return True
    doc = (test_case._testMethodDoc or "").lower()
    class_name = test_case.__class__.__name__.lower()
    return f"suite: {selected_suite.lower()}" in doc or selected_suite.lower() in class_name


def main():
    parser = argparse.ArgumentParser(description="Run random test cases for a selected suite.")
    parser.add_argument("--start-dir", default="tests")
    parser.add_argument("--pattern", default="test_*.py")
    parser.add_argument("--suite", default="all", choices=["all", "smoke", "health", "version"])
    parser.add_argument("--count", type=int, default=2)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    loader = unittest.TestLoader()
    discovered = loader.discover(start_dir=args.start_dir, pattern=args.pattern)
    all_cases = []
    collect_tests(discovered, all_cases)

    filtered = [t for t in all_cases if matches_suite(t, args.suite)]
    if not filtered:
        print(f"No test cases matched suite '{args.suite}'.")
        sys.exit(1)

    random.shuffle(filtered)
    selected = filtered if args.count <= 0 or args.count >= len(filtered) else filtered[: args.count]

    print(f"Suite: {args.suite} | Matched: {len(filtered)} | Selected random count: {len(selected)}")
    for idx, case in enumerate(selected, start=1):
        print(f"  {idx}. {case.id()}")

    subset_suite = unittest.TestSuite(selected)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(subset_suite)
    sys.exit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()
