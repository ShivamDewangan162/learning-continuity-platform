
def version_tuple(version):
    """Convert a version string into comparable integers."""
    try:
        return tuple(int(part) for part in version.split("."))
    except (ValueError, AttributeError):
        return (0,)


def diagnose_issue(issue_type, diagnostics, issue_description=None):
    """
    Diagnose a learning access issue using simulated
    diagnostic information.

    Returns failure category and recommended recovery action.
    """

    # Rule 1: Check storage
    if diagnostics.get("storage_low", False):
        return {
            "failure_category": "insufficient_storage",
            "recommended_action": (
                "Free up device storage and retry the download."
            )
        }

    # Rule 2: Check network stability
    if not diagnostics.get("network_stable", True):
        return {
            "failure_category": "network_interruption",
            "recommended_action": (
                "Switch to a stable network and retry."
            )
        }

    # Rule 3: Check application version
    current_version = diagnostics.get("app_version", "1.0.0")
    minimum_version = diagnostics.get(
        "minimum_app_version", "1.0.0"
    )

    if version_tuple(current_version) < version_tuple(minimum_version):
        return {
            "failure_category": "outdated_application",
            "recommended_action": (
                "Update the application to the latest supported version."
            )
        }

    # Rule 4: Check incomplete downloads
    if (
        issue_type == "download"
        and not diagnostics.get("download_complete", False)
    ):
        return {
            "failure_category": "incomplete_download",
            "recommended_action": (
                "Resume the interrupted download."
            )
        }

    # Rule 5: Symptom-specific recovery guidance
    if issue_description == "Video keeps buffering":
        return {
            "failure_category": "unclassified_failure",
            "recommended_action": (
                "Check your internet connection, restart playback, "
                "and try again. If buffering continues, contact support."
            )
        }

    # Rule 6: Generic failure
    return {
        "failure_category": "unclassified_failure",
        "recommended_action": (
            "Retry playback or download. "
            "If the issue continues, contact support."
        )
    }