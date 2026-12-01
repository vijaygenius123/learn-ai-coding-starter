from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_false_condition_never_runs_the_body():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}"""
    assert run(source) == ""
