import click
import io
import os
from click.testing import CliRunner

def test_env_file_path(tmp_path):
    env_file = tmp_path / "test.env"
    env_file.write_text("FOO=bar\n# comment\n\nBAZ=qux")

    @click.command()
    def cli():
        click.echo(f"{os.environ.get('FOO')}/{os.environ.get('BAZ')}")

    runner = CliRunner()
    result = runner.invoke(cli, env_file=env_file)
    assert result.output.strip() == "bar/qux"

def test_env_file_stream():
    env_stream = io.StringIO("FOO=bar\nBAZ=qux")

    @click.command()
    def cli():
        click.echo(f"{os.environ.get('FOO')}/{os.environ.get('BAZ')}")

    runner = CliRunner()
    result = runner.invoke(cli, env_file=env_stream)
    assert result.output.strip() == "bar/qux"

def test_env_file_precedence():
    @click.command()
    def cli():
        click.echo(os.environ.get("FOO"))

    # Runner env < env_file < invoke env
    runner = CliRunner(env={"FOO": "runner"})
    
    # env_file overrides runner
    result = runner.invoke(cli, env_file=io.StringIO("FOO=file"))
    assert result.output.strip() == "file"

    # invoke env overrides env_file
    result = runner.invoke(cli, env_file=io.StringIO("FOO=file"), env={"FOO": "invoke"})
    assert result.output.strip() == "invoke"

def test_env_file_no_equals():
    env_stream = io.StringIO("FOO\nBAR=")

    @click.command()
    def cli():
        click.echo(f"FOO:{os.environ.get('FOO')}|BAR:{os.environ.get('BAR')}")

    runner = CliRunner()
    result = runner.invoke(cli, env_file=env_stream)
    # FOO has no =, treated as empty value. BAR= is also empty.
    assert result.output.strip() == "FOO:|BAR:"

def test_default_unchanged():
    @click.command()
    def cli():
        click.echo(os.environ.get("FOO", "notset"))

    runner = CliRunner()
    result = runner.invoke(cli)
    assert result.output.strip() == "notset"