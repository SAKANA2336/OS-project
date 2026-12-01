# Report rebuild fonts

These unchanged DejaVu2.37 fonts match the report font manifest and are supplied with the full Bitstream Vera/Arev license. They are dependencies for deterministic report rebuilding. Run from the integration root: `python3 report/build-report.py --font-dir report/source/fonts`. Python>=3.10,reportlab==4.4.9 andpypdf==6.21.4 are required. The earlier font manifest describes their initial runtime acquisition;this integration supplies the exact files separately.
