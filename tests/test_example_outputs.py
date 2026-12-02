"""Every program in examples/ must print exactly the output recorded here."""

from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

# (example file name, exact stdout)
OUTPUTS = [
    ("arithmetic.slop", "7\n"),
    ("collatz.slop", "27 takes\n111\nsteps\n97 takes\n118\nsteps\n"),
    ("countdown.slop", "3\n2\n1\nliftoff\n"),
    ("doubling.slop", "26\n"),
    ("equality.slop", "✅\n❌\n❌\n"),
    (
        "factorial.slop",
        "5! =\n120\n20! =\n2432902008176640000\n25! =\n15511210043330985984000000\n",
    ),
    (
        "fib.slop",
        "fib\n0\n=\n0\nfib\n1\n=\n1\nfib\n2\n=\n1\nfib\n3\n=\n2\nfib\n4\n=\n3\n"
        "fib\n5\n=\n5\nfib\n6\n=\n8\nfib\n7\n=\n13\nfib\n8\n=\n21\nfib\n9\n=\n34\n"
        "fib\n10\n=\n55\nfib_loop(50) =\n12586269025\n",
    ),
    (
        "fizzbuzz.slop",
        "1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n",
    ),
    ("grouping.slop", "9\n"),
    ("hello.slop", "hello, slop\n"),
    ("logic.slop", "7\n9\n3\n5\n✅\n✅\n❌\n✅\n✅\n✅\n❌\n"),
    (
        "primes.slop",
        "2\nis prime\n3\nis prime\n5\nis prime\n7\nis prime\n11\nis prime\n13\nis prime\n"
        "17\nis prime\n19\nis prime\n23\nis prime\n29\nis prime\nfound\n10\nprimes below 31\n",
    ),
    (
        "scope.slop",
        "locked in\ncalm\nbumped\n2\ntimes\nnil\n<clanker bump>\n<clanker hallucinate>\n",
    ),
    (
        "strings.slop",
        "hello, Boots!\nquoted: ”slop”\nbackslash: \\\nline one\nline two\n✅\n✅\n❌\n❌\n",
    ),
    ("tab.slop", "name\tscore\n"),
]


@pytest.mark.parametrize(("name", "expected"), OUTPUTS, ids=[name for name, _ in OUTPUTS])
def test_example_output(name: str, expected: str):
    result = run_source((EXAMPLES / name).read_text(encoding="utf-8"))
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == expected
