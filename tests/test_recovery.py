
from src.recovery import diagnose_issue


def test_low_storage():
    result = diagnose_issue(
        "download",
        {"storage_low": True}
    )
    assert result["failure_category"] == "insufficient_storage"


def test_unstable_network():
    result = diagnose_issue(
        "playback",
        {"network_stable": False}
    )
    assert result["failure_category"] == "network_interruption"


def test_outdated_application():
    result = diagnose_issue(
        "playback",
        {
            "app_version": "1.0.0",
            "minimum_app_version": "2.0.0"
        }
    )
    assert result["failure_category"] == "outdated_application"


def test_incomplete_download():
    result = diagnose_issue(
        "download",
        {"download_complete": False}
    )
    assert result["failure_category"] == "incomplete_download"


def test_unclassified_failure():
    result = diagnose_issue(
        "playback",
        {}
    )
    assert result["failure_category"] == "unclassified_failure"


def test_storage_takes_priority():
    result = diagnose_issue(
        "download",
        {
            "storage_low": True,
            "network_stable": False
        }
    )
    assert result["failure_category"] == "insufficient_storage"
