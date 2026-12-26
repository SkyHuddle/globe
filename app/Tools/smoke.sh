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
# Save the required four launches before starting the extra recordings.
# A slow video encoder should never prevent review of the main screens.
case "${2:-all}" in
    screens) tabs=(passport places night map) ;;
    motion) tabs=(arrival ticket timeline recap) ;;
    all) tabs=(passport places night map arrival ticket timeline recap) ;;
    *) echo "Expected screens, motion or all" >&2; exit 2 ;;
esac
if [[ ${2:-all} != motion ]]; then
    xcrun simctl bootstatus "$device" -b
    xcrun simctl install "$device" "$1"
fi
mkdir -p launch
for tab in "${tabs[@]}"; do
    flags=(-startTab "$tab" -sampleBook YES)
    case "$tab" in
        night) flags=(-startTab places -sampleBook YES -showNightFlight YES) ;;
        recap) flags=(-startTab places -sampleBook YES -showNightFlight YES -previewRecap YES) ;;
        timeline) flags=(-startTab places -sampleBook YES -showNightFlight YES -previewTimeline YES) ;;
        arrival) flags=(-startTab map -previewArrival YES) ;;
        ticket) flags=(-startTab places -previewPersonal YES) ;;
    esac
    # Optional real-time footage for motion review. Video support depends
    # on the host. The launch and still image checks remain mandatory.
    recorder=""
    if [[ $tab == arrival ]]; then
        xcrun simctl io "$device" recordVideo --codec=h264 "launch/$tab.mp4" &
        recorder=$!
        sleep 1
    fi
    result=$(xcrun simctl launch --terminate-running-process "$device" com.example.GlobeProof "${flags[@]}")
    echo "$tab $result"
    pid=${result##*: }
    case "$tab" in
        map|night|timeline|recap) sleep 22 ;;
        arrival) sleep 43 ;;
        ticket) sleep 20 ;;
        *) sleep 12 ;;
    esac
    if [[ -n "$recorder" ]] && kill -0 "$recorder" 2>/dev/null; then
        kill -INT "$recorder" || true
        # Allow time to flush the movie without stalling the smoke tests.
        for _ in {1..15}; do
            kill -0 "$recorder" 2>/dev/null || break
            sleep 1
        done
        if kill -0 "$recorder" 2>/dev/null; then
            kill -TERM "$recorder" || true
        fi
        wait "$recorder" || echo "Simulator video capture unavailable"
    fi
    xcrun simctl io "$device" screenshot "launch/$tab.png"
    if ! kill -0 "$pid"; then
        echo "::error::App exited while launching $tab"
        find "$HOME/Library/Logs/DiagnosticReports" -name 'GlobeProof*.ips' -exec head -c 3600 {} \;
        exit 1
    fi
done
