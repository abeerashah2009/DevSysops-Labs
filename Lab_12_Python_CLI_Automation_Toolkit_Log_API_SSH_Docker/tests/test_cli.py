import json
from pathlib import Path
from click.testing import CliRunner
from opstool.cli import cli

def run(*args):
    return CliRunner().invoke(cli, list(args))

def test_summary_json(cfg_file):
    result = run("--config", str(cfg_file), "logs", "summary", "--format", "json")
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["parsed"] == 1000

def test_fail_on_error_rate_exit_code(cfg_file):
    result = run("--config", str(cfg_file), "logs", "summary", "--fail-on-error-rate", "5")
    assert result.exit_code == 3

def test_missing_config_is_clean_error(tmp_path):
    result = run("--config", str(tmp_path / "nope.yaml"), "logs", "summary")
    assert result.exit_code == 1
    assert "config file not found" in result.output

def test_report_written(cfg_file):
    result = run("--config", str(cfg_file), "logs", "report")
    assert result.exit_code == 0, result.output
    report = Path(result.output.strip())
    assert report.is_file()
    assert 'class="alert"' in report.read_text()
