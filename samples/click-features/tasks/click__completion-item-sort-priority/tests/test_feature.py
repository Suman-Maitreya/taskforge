import click
import pytest
from click.shell_completion import CompletionItem, BashComplete
from click.testing import CliRunner

def test_completion_item_priority_init():
    # Fails before change: TypeError: __init__() got an unexpected keyword argument 'priority'
    item = CompletionItem("test", priority=10)
    assert item.priority == 10

def test_completion_item_priority_slots():
    # Fails before change: AttributeError: 'CompletionItem' object has no attribute 'priority'
    item = CompletionItem("test", priority=5)
    assert "priority" in CompletionItem.__slots__
    assert item.priority == 5

def test_sorting_logic_descending():
    # Fails before change: output is in definition order, not priority order
    class MockComplete(BashComplete):
        def get_completion_args(self):
            return [], ""
        def get_completions(self, args, incomplete):
            return [
                CompletionItem("low", priority=-5),
                CompletionItem("high", priority=10),
                CompletionItem("medium", priority=5),
            ]

    comp = MockComplete(click.Command("test"), {}, "test", "TEST_COMPLETE")
    out = comp.complete()
    lines = [line.split(",")[1] for line in out.splitlines()]
    assert lines == ["high", "medium", "low"]

def test_stable_sort_with_none():
    # None and 0 should be treated as equal priority and maintain relative order
    class MockComplete(BashComplete):
        def get_completion_args(self):
            return [], ""
        def get_completions(self, args, incomplete):
            return [
                CompletionItem("none_first", priority=None),
                CompletionItem("zero", priority=0),
                CompletionItem("none_last", priority=None),
            ]

    comp = MockComplete(click.Command("test"), {}, "test", "TEST_COMPLETE")
    out = comp.complete()
    lines = [line.split(",")[1] for line in out.splitlines()]
    assert lines == ["none_first", "zero", "none_last"]

def test_integration_priority_cli():
    @click.command()
    @click.argument("arg", shell_complete=lambda ctx, param, inc: [
        CompletionItem("p1", priority=1),
        CompletionItem("p2", priority=2),
    ])
    def cli(arg):
        pass

    runner = CliRunner()
    result = runner.invoke(cli, env={
        "_CLI_COMPLETE": "bash_complete",
        "COMP_WORDS": "cli ",
        "COMP_CWORD": "1",
    })
    # p2 (priority 2) must come before p1 (priority 1)
    assert result.output.strip() == "plain,p2\nplain,p1"

def test_default_behavior_preserved():
    # Without priority, items stay in the order they were provided
    @click.command()
    @click.argument("arg", shell_complete=lambda ctx, param, inc: [
        CompletionItem("a"),
        CompletionItem("b"),
        CompletionItem("c"),
    ])
    def cli(arg):
        pass

    runner = CliRunner()
    result = runner.invoke(cli, env={
        "_CLI_COMPLETE": "bash_complete",
        "COMP_WORDS": "cli ",
        "COMP_CWORD": "1",
    })
    lines = [line.split(",")[1] for line in result.output.strip().splitlines()]
    assert lines == ["a", "b", "c"]