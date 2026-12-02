---
name: indian-passport-renewal-usa
description: >-
  End-to-end helper for renewing or re-issuing an Indian passport from the USA
  (adults and minors, Normal or Tatkal): reads the applicant's documents,
  fills the Government of India form on mportal.passportindia.gov.in by
  browser automation, prepares and uploads the ICAO 630x810 photo and the
  signature, fills and prints the annexures (Annexure D/E, change-of-appearance
  affidavit), books the VFS Global in-person appointment or prepares the
  courier packet, and checks the packet against past VFS deficiency notices.
  Use it whenever the user mentions renewing an Indian passport, an
  expiring or expired Indian passport, Passport Seva, mportal, an ARN, VFS
  Global passport services, ICAC, Annexure D/E, re-issue of a passport, a VFS
  "missing documents" notice, or a child's or dependent's Indian passport while
  living in the US, even if they only ask "what's the process" or share
  passport scans without naming the portal.
---

# Indian Passport Renewal from the USA

There are four stages:
1. The Government of India online form at **mportal.passportindia.gov.in**, which produces an ARN.
2. Uploading the photo, signature and documents on the same portal. There are 5 slots in total.
3. Paper forms: the annexures and the change-of-appearance affidavit, filled in, signed and notarized.
4. VFS Global: either an **in-person appointment** at one of the ~17 US centres (Columbus OH, Chicago, Atlanta and others), or the mail-in courier packet sent to the jurisdiction's ICAC.

Every field must match the current passport exactly. So do the document extraction first, and finish with a field-by-field check.

Read before acting:
- `references/portal-walkthrough.md`: the mportal wizard and its UI quirks.
- `references/vfs-booking-and-deficiencies.md`: the VFS appointment flow, its traps, and what VFS actually rejects.
- `references/jurisdictions-and-checklist.md`: consulate mapping and the packet contents.

## Stage 0: gather facts before touching any website

1. Read every document with the Read tool:
   - the passport photo page and its address/file-number page
   - the birth certificate (minors)
   - both parents' passports (minors)
   - US status (visa, I-797, I-94)
   - address proof
   - the photo to upload
2. Record:
   - the name, with given name and surname split exactly as printed
   - date of birth and place of birth
   - passport number, date and place of issue, **expiry**, and file number
   - the parents' names and passport numbers
   - the Indian address and its police station
   - the US address, phone and email (ask the user for these)
3. **Re-read the expiry date digit by digit.** A one-day error in the old passport's expiry date forced a full resubmission in practice. A submitted ARN cannot be edited, and the only fix is a new ARN.
4. Urgency:
   - Tatkal re-issue **is** available through VFS in the US, including for minors, and it has its own checklist PDF.
   - Normal processing takes about 3–6 weeks. VFS quoted about 21 days on a deficiency notice.
5. Jurisdiction comes from the US state (see the jurisdictions reference). For example, Ohio is under CGI New York but has a VFS centre in Columbus.
6. If the user has an earlier VFS **"Missing Documents/Incomplete Application"** notice, read it first. It is the best predictor of what will be rejected again. See the deficiencies reference.

## Stage 1: government form on mportal

Follow `references/portal-walkthrough.md`. Hard rules:

- **Credentials:** never type the user's password. Ask them to log in themselves. If they paste a password in chat, decline and suggest they change it.
- Start at `https://mportal.passportindia.gov.in/`. The older portals are dead ends.
- Names, date of birth, place of birth, parents' names and the old passport's details must match **character for character**.
- **Submit is irreversible.** Show the user the diff, then get an explicit yes before submitting. Record the ARN and the **passcode** that appears on the printout. You need both at the counter.
- If an earlier ARN is wrong, submit a new one. Pay and book **only** against the new ARN. The old ones stay "In Progress" and are ignored.

## Stage 2: uploads (photo, signature, documents)

- **Photo:** JPEG, exactly 630x810, white background, face 80–85% of the frame, 250 KB or less.
- **Signature:** JPEG, 100 KB or less.
- **Minors who can sign must upload a written signature.** VFS rejected a thumbprint because the child had signed the other documents. A thumbprint is only acceptable when the child cannot sign at all (roughly under 5) and uses a thumbprint everywhere.
  - A good source for the child's signature is a crop of the signed change-of-appearance affidavit.

Prepare the files with:

```bash
python3 scripts/prepare_photo.py INPUT.jpg OUTPUT.jpg              # photo -> 630x810, <=240KB
python3 scripts/prepare_photo.py INPUT.jpg OUTPUT.jpg --signature  # signature, <=95KB
```

**Upload limit:** there are **5 uploads per ARN, including the photo and signature**. The limit is enforced **silently**: the portal shows "Saving Data…", clears the form, and adds nothing. After every upload, check the attached-documents table.
- Upload in this order: photo, signature, birth certificate, both parents' passports merged into one PDF, then the applicant's old passport.
- The annexures (the Annexures category: A, B, C, D, E, F) then go on paper at VFS.
- Deleting an upload frees a slot. Deletion has no undo, so ask the user first.

**Print the application form only after the photo and signature are uploaded.** "Re-print with uploaded photo & sign" was a real deficiency. Then:
- Both parents sign page 4.
- The minor signs too, in blue or black ink.

## Stage 3: annexures and the affidavit (paper)

- **Annexure D** (minor; both parents): the #1 cause of rejection is "Not Notarized". Both parents sign **in front of the notary**, and the notary dates and seals it. Their signatures must match their passports.
- **Annexure E** is signed by the applicant. The **change-of-appearance and signature affidavit** is mandatory for every applicant, with a photo affixed, even when nothing has changed.
- **Filling a flat PDF form:** get the label coordinates with `pdftotext -bbox`, then overlay the values with `scripts/fill_pdf_overlay.py`. Inspect the render with Read and nudge any field that collides with its label.
  - Leave the signature lines and the date blank for the notary.
  - The optional ID rows (Aadhaar, Voter ID, PAN, DL) are "or" alternatives. Fill the ones you have.
- **Print** with `lp -d <printer> -o media=Letter -o fit-to-page FILE`. Check the queue with `lpstat -o`.

## Stage 4: VFS

Follow `references/vfs-booking-and-deficiencies.md`. In short:
- Use `visa.vfsglobal.com/usa/en/eoi` and choose: centre → **Passport Appointment** → **Passport Re-Issuance**.
- **Reference Number = the ARN with no hyphen.**
- For an **expired** passport, enter a **future** expiry date. That's VFS's own rule.
- Keep a single VFS tab open, or the session dies with error 401101.
- The user logs in and pays. The VFS service charge (about $19) is paid online; the passport and Tatkal fees are paid at the counter with a card or money order. Personal checks are not accepted.
- File and print the appointment letter.

Build a printed **final checklist with a status for each item**. Cross-check it against any earlier deficiency notice before the appointment.

## Verification (always)

After the summary page renders, run `get_page_text` and diff every field against the extracted facts. Known silent errors:
- address lines shifting down a field
- the phone number auto-filled from the profile
- the **emergency contact** auto-filled
- selects that visibly read "Select" even after a set
- hidden selects from earlier wizard steps receiving your value instead of the visible one

Fix any of these, re-verify, then submit.
