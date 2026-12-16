
import urllib.request
import urllib.error
from datetime import datetime

# Change this URL to the application you want to monitor
APP_URL = "http://localhost:4499"

TIMEOUT = 5


def check_application(url):
    print("=" * 45)
    print("       APPLICATION HEALTH CHECKER")
    print("=" * 45)

    print("Application URL:", url)
    print("Check Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Python-Health-Checker"}
        )

        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            status_code = response.status

            if 200 <= status_code < 400:
                print("Status: UP")
                print("HTTP Status Code:", status_code)
            else:
                print("Status: DOWN")
                print("HTTP Status Code:", status_code)

    except urllib.error.HTTPError as error:
        print("Status: DOWN")
        print("HTTP Status Code:", error.code)

    except urllib.error.URLError as error:
        print("Status: DOWN")
        print("Connection Error:", error.reason)

    except TimeoutError:
        print("Status: DOWN")
        print("Error: Request timed out")

    except Exception as error:
        print("Status: DOWN")
        print("Error:", error)

    print("=" * 45)


if __name__ == "__main__":
    check_application(APP_URL)
