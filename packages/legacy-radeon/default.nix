{ config, lib, pkgs, ... }:
{
  options.legacyRadeon.enable = lib.mkEnableOption "Radeon r600 native-fence support on Mesa 26.1.8";
  config = lib.mkIf config.legacyRadeon.enable {
    hardware.graphics.enable = true;
    hardware.graphics.package = import ./package.nix { inherit pkgs; };
  };
}
