---
name: ssh-ai-mirror
description: Control a remote Hyprland desktop via SSH and ai-mirror MCP.
---

Use the LAN host and graphical session user. Reuse an authenticated SSH socket if available.

```sh
ssh -T user@host '
export XDG_RUNTIME_DIR=/run/user/$(id -u)
export HYPRLAND_INSTANCE_SIGNATURE=$(hyprctl instances | awk "/^instance /{sub(/:$/,\"\",\$2);print \$2;exit}")
export WAYLAND_DISPLAY=$(hyprctl instances | awk "/wl socket:/{print \$3;exit}")
export DBUS_SESSION_BUS_ADDRESS=unix:path=$XDG_RUNTIME_DIR/bus
exec ai-mirror mcp'
```

MCP JSON-RPC over stdio: initialize → notifications/initialized → tools/list → status → index. Select the intended session if multiple exist. Request control(mode=agent), wait for owner=agent. Use windows/a11y_find or screenshot; input uses the latest frame and generation. Verify via wait/status. End with control(mode=off).
