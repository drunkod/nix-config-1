# Radeon r600 native fence (Mesa 26.1.8)

Port of https://github.com/d0d0-the-bird/mesa-r600-native-fence via the tested Mesa 26.0.0 adaptation. The patch passes a zero-fuzz check against Mesa 26.1.8. Compilation and desktop validation of this port are pending.

Import this module in a legacy Radeon NixOS configuration and enable it:

```nix
{
  imports = [ ./packages/legacy-radeon ];
  legacyRadeon.enable = true;
}
```

With this repository's flake-parts configuration, use `config.flake.modules.nixos.legacy-radeon` in the host's module list instead. HP's isolated Nixarchy configuration uses the same module and enable flag, with nixpkgs pinned to d58a46e3bc02d91ebe04667f8397752a749c0024.

The package restricts Gallium to r600 and llvmpipe and disables Vulkan. It is intentionally opt-in and version-checked. No default host is changed.
