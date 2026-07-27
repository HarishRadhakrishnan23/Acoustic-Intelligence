class DatasetLogger:

    def download_started(
        self,
        recording,
    ):
        print(
            f"Downloading: {recording.display_name}"
        )

    def download_success(
        self,
        result,
    ):
        print(
            f"✓ Saved to {result.path}"
        )

    def download_skipped(
        self,
        result,
    ):
        print(
            f"✓ Already exists: {result.path.name}"
        )

    def download_failed(
        self,
        result,
    ):
        print(
            f"✗ Failed: {result.error}"
        )