# Restore historical build intermediates

The [manifest](embedded-intermediates.json) records 20 old PyInstaller `.pkg` and `.pyz`
files as byte ranges inside executables in retained, Git-ignored ZIP archives. It records
archive and output SHA-256 values. The archive files must still be available; Git alone
does not retain them. The current r3 release and active preview are not covered.

From the repository root, with Python 3.12 or later, validate all recorded ranges:

```powershell
python docs/cleanup/restore-embedded-intermediates.py --repo . --manifest docs/cleanup/embedded-intermediates.json
```

To restore a single record, add its exact `source_path` from the manifest and choose a
**new folder outside the checkout**. The destination must not already exist:

```powershell
python docs/cleanup/restore-embedded-intermediates.py --repo . --manifest docs/cleanup/embedded-intermediates.json --only 'dist/m4b-preview-v1/build/HardwareBenchmark/HardwareBenchmark.pkg' --restore-to 'C:\path\to\new-recovery-folder'
```

Omit `--only` to restore all records. The helper verifies the ZIP and reconstructed
bytes against their recorded hashes and refuses to write over existing files or into
this checkout. It preserves the source-relative path below the recovery folder. A failed
multi-file batch can leave successfully restored files there; inspect or choose a new
folder for another attempt. It does not install or launch a build.
