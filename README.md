# ISO Metric Thread Generator for Autodesk Fusion 360

Generate extended ISO metric thread data in XML format for Autodesk Fusion 360. This tool creates thread definitions for sizes not included in Fusion's default library.

## Features

- Generate ISO metric threads for any size (0.5mm increments)
- Supports multiple pitch values (0.5, 1.0, 2.0mm, etc.)
- Tolerance classes: 6g (external) and 6H (internal)
- Output compatible with Fusion 360 thread library format
- No external dependencies (pure Python standard library)
- Interactive and command-line modes

## Installation

```bash
git clone https://github.com/yourusername/fusion-extended-iso-metric-thread-generator.git
cd fusion-extended-iso-metric-thread-generator
```

No dependencies to install - uses only Python 3.9+ standard library.

## Usage

### Command Line

```bash
# Generate threads from M12 to M60 (default reference range)
python generate_thread.py --reference -o ISOMetricOptical.xml

# Custom size range
python generate_thread.py --min 5 --max 100 -o threads.xml

# Custom pitches
python generate_thread.py --min 10 --max 50 --pitches 0.5 1.0 1.5 2.0 -o threads.xml

# Custom thread name
python generate_thread.py --min 20 --max 40 --name "My Custom Thread" --custom-name "Custom Metric" -o custom.xml
```

### Interactive Mode

```bash
python generate_thread.py -i
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `--min` | Minimum thread size (mm) | 12.0 |
| `--max` | Maximum thread size (mm) | 27.0 |
| `--increment` | Size increment (mm) | 0.5 |
| `--pitches` | List of pitches to generate | 0.5 1.0 2.0 |
| `--name` | Thread type name | "ISO Metric Optical" |
| `--custom-name` | Custom display name | "ISO Metric Optical Generated" |
| `-o, --output` | Output file path | stdout |
| `--reference` | Generate reference XML (M12-M60) | - |
| `-i, --interactive` | Interactive mode | - |

## Installing in Fusion 360

1. Generate your thread XML file
2. Copy the XML file to your Fusion 360 thread library:
   - **Windows**: `%localappdata%\Autodesk\webdeploy\production\<version>\Fusion\Server\Fusion\Configuration\ThreadData\`
   - **macOS**: `~/Library/Application Support/Autodesk/webdeploy/production/<version>/Fusion.app/Contents/Libraries/Applications/Fusion/Fusion/Server/Fusion/Configuration/ThreadData/`
3. Restart Fusion 360
4. The new threads will appear in the Thread dropdown

## Thread Calculations

The generator implements ISO 68-1 thread profile with ISO 965-1 tolerances:

- **External threads (6g class)**: Includes fundamental deviation and tolerance for bolts/screws
- **Internal threads (6H class)**: Includes fundamental deviation and tolerance for nuts/tapped holes
- **Tap drill sizes**: Automatically calculated and rounded to nearest 0.5mm

## Running Tests

```bash
# Run all unit tests
python test_generate_thread.py -v
```

Tests verify:
- Thread dimension calculations
- XML structure and formatting
- Exact match with reference file (`example/ISOMetricOpticalGenerated.xml`)

## Project Structure

```
├── generate_thread.py          # Main generator script
├── test_generate_thread.py     # Unit tests
├── requirements.txt            # Dependencies (none required)
├── README.md                   # This file
├── example/
│   └── ISOMetricOpticalGenerated.xml  # Reference output file
└── .github/
    └── workflows/
        └── test.yml            # CI workflow
```

## License

MIT License - feel free to use and modify for your needs.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Run tests: `python test_generate_thread.py`
4. Submit a pull request

All PRs are automatically tested against the reference file to ensure accuracy.
