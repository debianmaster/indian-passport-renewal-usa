# indian-passport-renewal-usa (Claude skill)

This Claude Code / Claude.ai skill renews or re-issues an Indian passport from the USA. It covers adults and minors, Normal or Tatkal.

What it does:
- Extracts the facts from the applicant's documents.
- Fills the mportal.passportindia.gov.in form through browser automation.
- Prepares the ICAO 630x810 photo and the signature.
- Fills the annexures (D, E) and the change-of-appearance affidavit.
- Books a VFS Global in-person appointment, or prepares the courier packet.
- Checks everything against real VFS deficiency notices.

## Install
```bash
git clone https://github.com/debianmaster/indian-passport-renewal-usa ~/.claude/skills/indian-passport-renewal-usa
```

## Layout
- `SKILL.md`: the workflow and the hard rules
- `references/portal-walkthrough.md`: the mportal wizard, page by page, with its UI quirks and the 5-upload limit
- `references/vfs-booking-and-deficiencies.md`: the VFS booking flow, its traps, and what VFS rejects
- `references/jurisdictions-and-checklist.md`: consulate mapping, ICAC addresses and the packet checklist
- `scripts/prepare_photo.py`: photo/signature resizer (needs Pillow)
- `scripts/fill_pdf_overlay.py`: writes text onto flat PDF forms (needs poppler and ImageMagick)

Requirements change often. Always re-check the live VFS checklist before submitting. This is not legal advice.
