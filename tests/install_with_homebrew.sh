#!/usr/bin/env bash
# Installs the commit that is checked out the way a release is installed: with the formula of zejj42/homebrew-tap,
# pointed at an archive of this commit. For GitHub Actions; on your own machine it would replace your leet-runner.
set -euo pipefail
[ -n "${CI:-}" ] || { echo "Only for CI." >&2; exit 1; }
cd "$(dirname "$0")/.."

version="$(sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml)"
archive="${RUNNER_TEMP:-/tmp}/leet-runner-$version.tar.gz"
git archive --format=tar.gz --prefix="leet-runner-$version/" -o "$archive" HEAD
checksum="$(shasum -a 256 "$archive" | cut -d' ' -f1)"

brew tap zejj42/tap
formula="$(brew --repository zejj42/tap)/Formula/leet-runner.rb"
sed -i.bak -E "s|^  url .*|  url \"file://$archive\"|; s|^  sha256 .*|  sha256 \"$checksum\"|" "$formula"
HOMEBREW_NO_AUTO_UPDATE=1 brew install zejj42/tap/leet-runner
