# Releasing Flags Revamp

## Before

- [ ] The font works on Windows: `dist/test.html` in Chrome or Edge and in Firefox says that all samples match, and Word or
      Notepad shows the flags and emojis with their colours.
- [ ] `dist/test.html` matches on Android.
- [ ] The tests in [BUILDING.md](BUILDING.md) pass, if the fonts changed since they last did.
- [ ] `release-notes.md` says what is new, and names the files with the right version.
- [ ] `python release.py` packs the files into `release/`, and one of the zips was opened and installed from.

## Going public (once)

- [ ] The finished branch is merged into `main`.
- [ ] Settings > General > Danger Zone > Change visibility > Public. Everyone then sees all files and the whole history.
- [ ] Website: Settings > Pages > Source > GitHub Actions, then Actions > Website > Run workflow. It uploads `dist/`.
- [ ] The website opens without being signed in, and its downloads, picker and device test work.

## The release

- [ ] Releases > Draft a new release, with the tag `v2.3` on `main` and the title "Flags Revamp 2.3".
- [ ] The text of `release-notes.md`, and the files in `release/`.
- [ ] Publish it, then download a zip as a visitor and install from it.
