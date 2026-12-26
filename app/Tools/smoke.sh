#!/bin/bash
# Launch each tab on a disposable GitHub-hosted Simulator. Save views for
# manual review only. No pixel comparisons or performance assertions.
set -euo pipefail
device=$(xcrun simctl list devices available -j | python3 -c '
import json, sys
phones = [d for runtime, devices in json.load(sys.stdin)["devices"].items()
          if "iOS" in runtime for d in devices if d["name"].startswith("iPhone")]
print(next((d for d in phones if d["name"] == "iPhone 17"), phones[0])["udid"])
')
xcrun simctl bootstatus "$device" -b
xcrun simctl install "$device" "$1"
mkdir -p launch
for tab in map places passport; do
    result=$(xcrun simctl launch --terminate-running-process "$device" com.example.GlobeProof -startTab "$tab")
    echo "$tab $result"
    pid=${result##*: }
    if [[ $tab == map ]]; then sleep 15; else sleep 4; fi
    xcrun simctl io "$device" screenshot "launch/$tab.png"
    if ! kill -0 "$pid"; then
        echo "::error::App exited while launching $tab"
        find "$HOME/Library/Logs/DiagnosticReports" -name 'GlobeProof*.ips' -exec head -c 3600 {} \;
        exit 1
    fi
done
