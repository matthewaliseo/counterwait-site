#!/usr/bin/env python3
"""Flip an Android remote off switch in config/android.json.

Shape (spec: counterwait-android docs/specs/remote-switches.md):
{"v":1,"off":{"<feature>":{"minimumBuild":245,"message":"..."}},
 "notice":{"id":"...","message":"...","minimumBuild":245}}
"""
import json, sys, datetime

PATH = "config/android.json"
FEATURES = {"healthPay", "cameraWorkouts", "buddyLinks", "backupRestore",
            "googleSync", "googleInvites"}
MAX_MESSAGE = 300
MAX_BYTES = 64 * 1024


def main(action, feature, minimum_build, message):
    with open(PATH) as f:
        cfg = json.load(f)
    cfg.setdefault("v", 1)
    cfg.setdefault("off", {})
    message = message.strip()
    if len(message) > MAX_MESSAGE:
        sys.exit(f"message is {len(message)} characters; the most is {MAX_MESSAGE}")
    build = minimum_build.strip()
    if build and not build.isdigit():
        sys.exit("minimum_build must be a whole number or empty")

    if action in ("off", "on"):
        if feature not in FEATURES:
            sys.exit(f"unknown feature {feature!r}; one of {sorted(FEATURES)}")
        if action == "off":
            entry = {}
            if build:
                entry["minimumBuild"] = int(build)
            if message:
                entry["message"] = message
            cfg["off"][feature] = entry
        else:
            cfg["off"].pop(feature, None)
    elif action == "notice":
        if not message:
            sys.exit("a notice needs a message")
        notice = {"id": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d-%H%M%S"),
                  "message": message}
        if build:
            notice["minimumBuild"] = int(build)
        cfg["notice"] = notice
    elif action == "clear-notice":
        cfg.pop("notice", None)
    else:
        sys.exit(f"unknown action {action!r}")

    text = json.dumps(cfg, separators=(",", ":"), sort_keys=True) + "\n"
    if len(text.encode()) > MAX_BYTES:
        sys.exit("file would be over 64 KB")
    with open(PATH, "w") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main(*sys.argv[1:5])
