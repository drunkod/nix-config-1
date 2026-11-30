{ pkgs }:
assert pkgs.lib.assertMsg (pkgs.mesa.version == "26.1.8") "legacy-radeon: revalidate native fence patch for this Mesa version";
(pkgs.mesa.override {
  galliumDrivers = [ "r600" "llvmpipe" ];
  vulkanDrivers = [];
}).overrideAttrs (old: {
  patches = (old.patches or []) ++ [ ./r600-native-fence-mesa26.1.8.patch ];
  postFixup = (old.postFixup or "") + ''
    mkdir -p "$spirv2dxil"
  '';
})
