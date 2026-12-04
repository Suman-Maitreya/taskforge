import click
from click.testing import CliRunner

def test_default_column_spacing():
    @click.command()
    @click.option("--name", help="The name to greet.")
    def cli(name):
        pass

    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    # Default spacing is 2. "--name TEXT" is 11 chars. 
    # Total 13 chars before description starts.
    assert "  --name TEXT  The name to greet." in result.output

def test_custom_column_spacing_context():
    @click.command(context_settings={"help_column_spacing": 5})
    @click.option("--name", help="The name to greet.")
    def cli(name):
        pass

    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    # 11 chars + 5 spaces = 16 chars before description.
    assert "  --name TEXT     The name to greet." in result.output

def test_custom_column_spacing_inheritance():
    @click.group(context_settings={"help_column_spacing": 1})
    def cli():
        pass

    @cli.command()
    @click.option("--foo", help="Foo help.")
    def sub(foo):
        pass

    runner = CliRunner()
    result = runner.invoke(cli, ["sub", "--help"])
    # "--foo TEXT" is 10 chars. 10 + 1 = 11.
    assert "  --foo TEXT Foo help." in result.output

def test_measure_table_compatibility():
    from click.formatting import HelpFormatter
    # Ensure measure_table logic still works with the new spacing logic.
    formatter = HelpFormatter(col_spacing=10)
    rows = [("--short", "desc"), ("--very-long-option-name", "desc")]
    formatter.write_dl(rows)
    output = formatter.getvalue()
    # "--very-long-option-name" is 23 chars. 
    # With col_max=30, it fits. 23 + 10 = 33.
    assert "--very-long-option-name          desc" in output

def test_formatter_direct_usage():
    from click.formatting import HelpFormatter
    formatter = HelpFormatter(col_spacing=4)
    formatter.write_dl([("opt", "value")])
    # "opt" (3) + 4 spaces = 7
    assert "opt    value" in formatter.getvalue()