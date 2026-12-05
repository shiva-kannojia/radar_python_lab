# Radar Sensor Pytest

A small pytest project that sends a UDP payload from a client to a local
server and checks that the bytes arrive intact. The server binds to
`127.0.0.1` and uses a port assigned by the operating system.

- [UDP transport](transport/udp.py)
- [UDP test](tests/test_udp.py)

## Run on Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
pytest -k test_sends_payload_over_udp -vv -s
```

## Run on Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
pytest -k test_sends_payload_over_udp -vv -s
```

Use `-m entry` to select the quick test by marker. The project runner also
accepts pytest options.

```powershell
python run_tests.py -m entry -vv -s
```

`-vv` shows the test name and result. `-s` shows any output the test prints.

## Format the code

```powershell
python -m pip install black
python -m black transport tests
```

The shared CI command, `bash scripts/run_ci.sh`, writes `reports/junit.xml`
and `reports/coverage.xml`.

## Contribute on GitHub

Clone the repository and create a feature branch from `main`.

```bash
git clone https://github.com/shiva-kannojia/radar_python_lab.git
cd radar_python_lab
git switch -c feature/add-udp-test
```

Open the repository’s **Actions** tab. The [workflow](.github/workflows/tests.yml)
runs on pushes to `main`, pull requests targeting `main`, and manual
dispatch. It uses Ubuntu with Python
3.11, 3.12 and 3.13. Reports appear as downloadable artifacts for each version.

After committing, push your feature branch and open a pull request targeting
`main`.

## Connect Jenkins

1. Have a Linux agent with Python 3.11–3.13, the Python venv module, Bash, Git,
   and package index access. Give it the label `linux` or change the label in
   [Jenkinsfile](Jenkinsfile). Install the Pipeline, Git, and JUnit plugins if
   your Jenkins instance does not already have them.
2. Create a **Pipeline** job. Under **Pipeline**, select **Pipeline script from
   SCM**, choose **Git**, enter your repository URL, configure credentials if
   it is private, set the branch to `*/main`, and use script path `Jenkinsfile`.
3. Click **Build Now** once so Jenkins loads the pipeline and registers the
   polling trigger. The job checks for SCM changes at five-minute intervals
   and builds when it detects a change. Open the build’s test results or
   archived artifacts to inspect the reports.

References: [pytest documentation](https://docs.pytest.org/en/stable/),
[Python standard library](https://docs.python.org/3/library/),
[GitHub Actions for Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python),
[Jenkins Pipeline syntax](https://www.jenkins.io/doc/book/pipeline/syntax/).
