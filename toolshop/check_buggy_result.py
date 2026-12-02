"""Verify that a BUGGY run reproduced a documented guest-facing failure."""

import os
import sys
from pathlib import Path
from xml.etree import ElementTree

# Match observed assertion messages so a timeout in the same test cannot count.
KNOWN_FAILURES = {
    "test_sort_selected_direction_orders_visible_results[name-asc]": (
        "BUG-001",
        "AssertionError: Name (A - Z): displayed",
    ),
    "test_contact_topic_options_offer_supported_help_subjects": (
        "BUG-004",
        "Error 101: Subject not found",
    ),
}


def main(pytest_status: int, report: Path) -> None:
    if pytest_status not in (0, 1):
        raise SystemExit(f"pytest exited with code {pytest_status} before completing the suite.")

    try:
        cases = ElementTree.parse(report).findall(".//testcase")
    except (OSError, ElementTree.ParseError) as error:
        raise SystemExit(f"Could not read the BUGGY JUnit report: {error}") from error

    passed = 0
    failed = 0
    errors = 0
    skipped = 0
    reproduced = set()
    for case in cases:
        failure = case.find("failure")
        if case.find("error") is not None:
            errors += 1
        elif case.find("skipped") is not None:
            skipped += 1
        elif failure is not None:
            failed += 1
            expected = KNOWN_FAILURES.get(case.get("name"))
            if expected and expected[1] in failure.get("message", ""):
                reproduced.add(expected[0])
        else:
            passed += 1

    summary = (
        "### Toolshop BUGGY\n\n"
        f"Pytest: **{passed} passed, {failed} failed, {errors} errors, {skipped} skipped**.\n\n"
        f"Documented failures reproduced: {', '.join(sorted(reproduced)) or 'none'}.\n\n"
        "See the `buggy-chromium-report` artifact for every test result.\n"
    )
    print(summary)
    if summary_path := os.environ.get("GITHUB_STEP_SUMMARY"):
        Path(summary_path).write_text(summary, encoding="utf-8")

    if errors or not passed:
        raise SystemExit("BUGGY suite did not complete with passing tests and zero setup errors.")
    if pytest_status != 1 or not reproduced:
        raise SystemExit("No documented BUGGY failure was verified.")


if __name__ == "__main__":
    main(int(sys.argv[1]), Path(sys.argv[2]))
