import os
import sys
import requests

URL = "https://www.taktikbook.lk/locations/milano-cineplex"
KEYWORD = os.environ.get("KEYWORD", "doomsday").strip().lower()
NTFY_TOPIC = os.environ.get("NTFY_TOPIC")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
}


def notify(message: str) -> None:
    resp = requests.post(
        f"https://ntfy.sh/{NTFY_TOPIC}",
        data=message.encode("utf-8"),
        headers={
            "Title": "Avengers: Doomsday Tickets Open!",
            "Priority": "urgent",
            "Tags": "movie_camera,rotating_light",
        },
        timeout=15,
    )
    resp.raise_for_status()


def main() -> None:
    if not NTFY_TOPIC:
        print("Error: NTFY_TOPIC environment variable is not set.", file=sys.stderr)
        sys.exit(1)

    resp = requests.get(URL, headers=HEADERS, timeout=15)
    resp.raise_for_status()

    body = resp.text.lower()
    print(
        f"Checking for {KEYWORD!r} (status={resp.status_code}, bytes={len(resp.text)}, has_milano={'milano' in body})"
    )

    if KEYWORD in body:
        notify(f"Tickets are live at Milano Cineplex Kegalle! Book now: {URL}")
        print("Match found! Notification sent.")
    else:
        print("Not listed yet.")


if __name__ == "__main__":
    main()
