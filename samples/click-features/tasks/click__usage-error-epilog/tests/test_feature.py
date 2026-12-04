import click
from click.testing import CliRunner
import pytest

def test_usage_error_epilog():
    @click.command()
    def cli():
        raise click.UsageError("Standard error", epilog="Check https://example.com/help")

    runner = CliRunner()
    result = runner.invoke(cli)
    assert "Error: Standard error" in result.output
    assert "Check https://example.com/help" in result.output
    # Ensure epilog is on a new line after the error
    assert "Error: Standard error\nCheck https://example.com/help" in result.output

def test_bad_parameter_epilog():
    @click.command()
    @click.option("--name")
    def cli(name):
        if name != "admin":
            # Pass param so format_message includes the option name
            ctx = click.get_current_context()
            param = ctx.command.params[0]
            raise click.BadParameter("Invalid name", ctx=ctx, param=param, epilog="Contact support")

    runner = CliRunner()
    result = runner.invoke(cli, ["--name", "guest"])
    assert "Error: Invalid value for '--name': Invalid name" in result.output
    assert "Contact support" in result.output

def test_usage_error_no_epilog_default():
    @click.command()
    def cli():
        raise click.UsageError("Standard error")

    runner = CliRunner()
    result = runner.invoke(cli)
    assert "Error: Standard error" in result.output
    # Should not have extra trailing newline or text
    assert result.output.strip().endswith("Error: Standard error")

def test_manual_usage_error_with_context_and_epilog():
    @click.command()
    @click.pass_context
    def manual(ctx):
        raise click.UsageError("Manual error", ctx=ctx, epilog="Manual epilog")

    runner = CliRunner()
    result = runner.invoke(manual)
    assert "Try 'manual --help' for help." in result.output
    assert "Error: Manual error" in result.output
    assert "Manual epilog" in result.output
    # Check order: Usage -> Hint -> Error -> Epilog
    assert result.output.index("Error:") < result.output.index("Manual epilog")

def test_exception_attribute_access():
    epilog_text = "Some info"
    ex = click.UsageError("msg", epilog=epilog_text)
    assert ex.epilog == epilog_text
    
    ex_bad = click.BadParameter("msg", epilog=epilog_text)
    assert ex_bad.epilog == epilog_text