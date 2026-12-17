"""Challenge 1 · The connection to your observability service.

The shop calls only these three functions. It does not know which service you use.
Read the keys from environment variables (file .env). Never write a key in the code.
"""
from __future__ import annotations

import os

import requests
from dotenv import load_dotenv

load_dotenv()

# Write the name of your service, as `make draw` gives it. Example: "PostHog".
SERVICE = "Umami"
HOST = os.getenv("OBSERVABILITY_HOST")
WEBSITE_ID = os.getenv("OBSERVABILITY_KEY")


def track(event: str, user_id: str, properties: dict) -> None:
    """Send one event of the user `user_id`, with its properties."""
    if not HOST or not WEBSITE_ID:
        return

    try:
        requests.post(
            f"{HOST}/api/send",
            json={
                "payload": {
                    "hostname": "cestia.local",
                    "url": "/",
                    "website": WEBSITE_ID,
                    "name": event,
                    "data": {
                        **properties,
                        "user_id": user_id
                    },
                },
                "type": "event",
            },
            headers={"User-Agent": "Cestia/1.0"},
            timeout=10,
        ).raise_for_status()

    except (requests.RequestException, OSError):
        pass


def capture_error(error: Exception, user_id: str, properties: dict) -> None:
    """Send one error (exception) that occurred during a request of the user `user_id`."""
    # TODO
    track(
        "error",
        user_id,
        {
            **properties,
            "error_type": type(error).__name__,
            "error_message": str(error),
        },
    )


def flush() -> None:
    """Make sure that all the events are sent. The programs call it before they stop."""
    # Umami events are sent synchronously by track(), so there is no queue to flush.
