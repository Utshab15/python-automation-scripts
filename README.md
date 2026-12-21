# Python Automation Scripts 🐍

A small collection of Python scripts that automate everyday tasks.
Each script is standalone and runs from the command line.

| Script | What it does | Dependency |
|---|---|---|
| `file_organizer.py` | Sorts a messy folder into Images / Videos / Music / Documents / Code / Archives | none |
| `web_scraper.py` | Prints the title and links of any web page | none |
| `password_strength.py` | Scores a password and gives improvement tips | none |
| `qr_generator.py` | Turns text or a link into a QR code PNG | `qrcode[pil]` |

## Usage

```bash
# tidy up your Downloads folder (preview first)
python file_organizer.py "C:\Users\me\Downloads" --dry-run
python file_organizer.py "C:\Users\me\Downloads"

# scrape a page
python web_scraper.py https://github.com/Utshab15

# check a password
python password_strength.py "MyP@ssw0rd"

# make a QR code
pip install -r requirements.txt
python qr_generator.py "https://github.com/Utshab15" my_qr.png
```

## Why

These are the kind of little tools I use day to day - and each one is a good
excuse to practise file handling, `urllib`, regex and image output.
