#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
testdir=$(mktemp -d)
trap 'rm -rf "$testdir"' EXIT
${CC:-cc} -std=c11 -Wall -Wextra -Werror -pedantic -Imain main/control.c tests/test.c -o "$testdir/control"
"$testdir/control"
${CC:-cc} -std=c11 -Wall -Wextra -Werror -pedantic -Imain main/control.c main/protocol.c tests/bench.c -o "$testdir/bench"
"$testdir/bench"
