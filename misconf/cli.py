import argparse
from misconf.core.engine import Engine
from misconf.checks.laravel import (
    debug,
    env,
    headers,
    cors,
    ratelimit
)

BANNER = r"""
 _____ ______   ___  ________  ________  ________  ________   ________ 
|\   _ \  _   \|\  \|\   ____\|\   ____\|\   __  \|\   ___  \|\  _____\
\ \  \\\__\ \  \ \  \ \  \___|\ \  \___|\ \  \|\  \ \  \\ \  \ \  \__/ 
 \ \  \\|__| \  \ \  \ \_____  \ \  \    \ \  \\\  \ \  \\ \  \ \   __\
  \ \  \    \ \  \ \  \|____|\  \ \  \____\ \  \\\  \ \  \\ \  \ \  \_|
   \ \__\    \ \__\ \__\____\_\  \ \_______\ \_______\ \__\\ \__\ \__\ 
    \|__|     \|__|\|__|\_________\|_______|\|_______|\|__| \|__|\|__| 
                       \|_________|                                    

        Misconf v1.0 – Detecting common framework misconfigurations
"""

def main():
    print(BANNER)
    parser = argparse.ArgumentParser(
        description="Scan web applications for common framework misconfigurations."
    )
    parser.add_argument("-u", "--url", required=True, help="Target URL to scan")
    args = parser.parse_args()

    url = args.url.rstrip("/")

    engine = Engine()

    checks = [
        debug.check_laravel_debug_mode,
        env.check_env_file_exposure,
        headers.check_laravel_security_headers,
        cors.check_cors_misconfiguration,
        ratelimit.check_ratelimit_misconfiguration,
    ]

    results = engine.run(checks, url)

    if not results:
        print("No misconfigurations found!")
        return

    print(f"\nMisconfigurations found at {url}:")
    for r in results:
        print(f"- [{r['severity'].upper()}] {r['name']}: {r['evidence']} (confidence {r['confidence']})")

if __name__ == "__main__":
    main()