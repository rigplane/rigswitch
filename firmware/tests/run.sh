#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
shared=../esphome/components/rigswitch
testdir=$(mktemp -d)
trap 'rm -rf "$testdir"' EXIT
${CC:-cc} -std=c11 -Wall -Wextra -Werror -pedantic -Imain -I"$shared" "$shared/control.c" tests/test.c -o "$testdir/control"
"$testdir/control"
${CC:-cc} -std=c11 -Wall -Wextra -Werror -pedantic -Imain -I"$shared" "$shared/control.c" main/protocol.c tests/bench.c -o "$testdir/bench"
"$testdir/bench"
${CC:-cc} -std=c11 -Wall -Wextra -Werror -pedantic -I"$shared" "$shared/control.c" "$shared/local.c" ../esphome/tests/local.c -o "$testdir/local"
"$testdir/local"
