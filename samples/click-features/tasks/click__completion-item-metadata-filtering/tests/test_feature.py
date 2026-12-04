import os
import click
from click.shell_completion import CompletionItem, BashComplete

def test_filter_completions_prefix():
    comp = BashComplete(click.Command("test"), {}, "test", "TEST_COMPLETE")
    items = [
        CompletionItem("apple"),
        CompletionItem("banana"),
        CompletionItem("apricot"),
    ]
    filtered = comp.filter_completions(items, "ap")
    assert [i.value for i in filtered] == ["apple", "apricot"]

def test_filter_completions_hidden():
    comp = BashComplete(click.Command("test"), {}, "test", "TEST_COMPLETE")
    items = [
        CompletionItem("visible"),
        CompletionItem("hidden", hidden=True),
    ]
    filtered = comp.filter_completions(items, "")
    assert [i.value for i in filtered] == ["visible"]

def test_filter_completions_empty_incomplete():
    comp = BashComplete(click.Command("test"), {}, "test", "TEST_COMPLETE")
    items = [
        CompletionItem("a"),
        CompletionItem("b"),
    ]
    filtered = comp.filter_completions(items, "")
    assert [i.value for i in filtered] == ["a", "b"]

def test_custom_filter_subclass():
    class CustomComplete(BashComplete):
        def filter_completions(self, completions, incomplete):
            return [i for i in completions if i.meta_tag == "keep"]

    comp = CustomComplete(click.Command("test"), {}, "test", "TEST_COMPLETE")
    items = [
        CompletionItem("one", meta_tag="keep"),
        CompletionItem("two", meta_tag="drop"),
    ]
    filtered = comp.filter_completions(items, "")
    assert [i.value for i in filtered] == ["one"]

def test_complete_calls_filter(monkeypatch):
    @click.command()
    @click.argument("arg", shell_complete=lambda ctx, param, inc: [
        CompletionItem("foo"),
        CompletionItem("bar"),
        CompletionItem("fooz", hidden=True)
    ])
    def cli(arg):
        pass

    monkeypatch.setenv("COMP_WORDS", "cli f")
    monkeypatch.setenv("COMP_CWORD", "1")
    
    comp = BashComplete(cli, {}, "cli", "CLI_COMPLETE")
    out = comp.complete()
    # Should only have 'foo' because 'bar' doesn't start with 'f' 
    # and 'fooz' is hidden.
    assert out == "plain,foo"