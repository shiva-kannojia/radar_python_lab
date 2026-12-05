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

## Push to GitHub

Create an empty repository named `radar-sensor-pytest` and run the following
from inside the project folder. Replace the example
remote URL with the one GitHub shows for your repository.

```bash
git init -b master
git add .
git commit -m "Add radar Python and pytest learning lab"
git remote add origin https://github.com/YOUR-USERNAME/radar-sensor-pytest.git
git push -u origin master
```

Open the repository’s **Actions** tab. The [workflow](.github/workflows/tests.yml)
runs on pushes to `master`, pull requests targeting `master`, and manual
dispatch. It uses Ubuntu with Python
3.11, 3.12 and 3.13. Reports appear as downloadable artifacts for each version.

For later changes, branch from an up-to-date `master`, for example with
`git switch -c feature/add-udp-test`. Push the feature branch and open a
pull request targeting `master`.

## Connect Jenkins

1. Have a Linux agent with Python 3.11–3.13, the Python venv module, Bash, Git,
   and package index access. Give it the label `linux` or change the label in
   [Jenkinsfile](Jenkinsfile). Install the Pipeline, Git, and JUnit plugins if
   your Jenkins instance does not already have them.
2. Create a **Pipeline** job. Under **Pipeline**, select **Pipeline script from
   SCM**, choose **Git**, enter your repository URL, configure credentials if
   it is private, set the branch to `*/develop`, and use script path
   `Jenkinsfile`. To try the schedule before merging, point the job at the
   feature branch containing the updated Jenkinsfile.
3. Click **Build Now** once so Jenkins loads the pipeline and registers the
   nightly trigger. Jenkins queues the job every day at 22:30 Berlin time.
   Open the build’s test results or
   archived artifacts to inspect the reports.

References: [pytest documentation](https://docs.pytest.org/en/stable/),
[Python standard library](https://docs.python.org/3/library/),
[GitHub Actions for Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python),
[Jenkins Pipeline syntax](https://www.jenkins.io/doc/book/pipeline/syntax/).
