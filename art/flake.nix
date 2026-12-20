{
  description = "README art for the haskell-miso organization";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";

  outputs = { nixpkgs, ... }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = [
            (pkgs.python3.withPackages (p: [ p.fonttools p.brotli ]))
            pkgs.bun
            pkgs.pngquant
            pkgs.oxipng
          ] ++ pkgs.lib.optional pkgs.stdenv.hostPlatform.isLinux pkgs.chromium;

          # The fonts are pinned with nixpkgs, so the SVGs come out the same.
          INTER_TTF = "${pkgs.inter}/share/fonts/truetype/InterVariable.ttf";
          MONO_TTF = "${pkgs.jetbrains-mono}/share/fonts/truetype/JetBrainsMono-Medium.ttf";

          # nixpkgs has no Chromium for macOS: use Google Chrome there.
          shellHook = if pkgs.stdenv.hostPlatform.isLinux
            then ''export CHROME=${pkgs.chromium}/bin/chromium''
            else ''export CHROME="''${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"'';
        };
      });
    };
}
