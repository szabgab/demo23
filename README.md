# Desktop calculator

A simple desktop calculator for addition, subtraction, multiplication, division,
and sine, cosine and tangent.

## Run from source

Install Python 3 and Tkinter (on Debian/Ubuntu, install the `python3-tk` package),
then run:

```sh
python calculator.py
```

Use the buttons or keyboard digits, decimal point, `+`, `-`, `*`, `/` and Enter.
Press Escape or **C** to clear.
The **sin**, **cos** and **tan** buttons apply to the displayed angle in degrees.

Run the tests with `python -m unittest -v test_calculator`.

## Download an executable

The **Build calculator** GitHub Actions workflow builds the application on
Windows, Linux and macOS. Every successful push creates a
[GitHub release](../../releases) with executables for all three platforms.
Download the matching release asset:

- Windows: run `Calculator.exe`.
- Linux: extract `Calculator-linux.tar.gz`, then run `./Calculator`.
- macOS: extract `Calculator-macos.zip`, then open `Calculator.app`.

Builds are also available as artifacts from completed workflow runs, including
pull request and manually dispatched runs.

The builds are unsigned; your operating system may warn before opening them.
The Linux build requires a graphical desktop and compatible system libraries.

To build locally, install PyInstaller 6.17.0 and run
`python -m PyInstaller --onefile --windowed --name Calculator calculator.py`
on the target operating system. Output is written to `dist/`.