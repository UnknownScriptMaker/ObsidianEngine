# ObsidianEngine
A engine with a mix of FNF and OSU in one app! [ Available for PC Only ]

## Release artifacts
To generate a Python source zip and (optionally) a Windows `.exe` build, run:

```bash
python scripts/build_release.py
```

Notes:
- The script always creates `release/obsidian_engine_py.zip` containing the `.py` sources.
- The `.exe` build uses `pyinstaller` if it is available in your environment.
- To skip the executable build, run `python scripts/build_release.py --skip-exe`.
