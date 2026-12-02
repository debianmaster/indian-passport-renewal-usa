# mportal.passportindia.gov.in — page-by-page walkthrough

The wizard has 9 steps after login. This file records what each page asks,
the right answers for common cases, and the UI quirks that break naive
automation. All observations are from a successful minor re-issue (July 2026);
page layouts may drift — always screenshot before clicking.

## Getting to the form

1. `https://mportal.passportindia.gov.in/mission/` → user logs in via
   **Applicant Login** (never handle credentials yourself; wait for the user
   to say they're done, then screenshot to confirm the Services page).
2. Services → **Fresh Passport/Re-Issue of Passport**.
3. An **AutoPopulate** page offers to prefill from the old passport number +
   DOB via OTP. The OTP may go to an unreachable Indian number — click
   **Skip For Now** and fill manually; you already have every fact from the
   documents.

## UI quirks (read first — these cost real time)

- **Text inputs ignore `form_input`.** The tool reports `Set text value to ""`
  and nothing sticks (Angular controlled inputs). Click the field, then use
  `computer type`. To replace existing text, `triple_click` first.
- **Selects half-work with `form_input`** — sometimes the value visually
  resets to "Select" with a validation error. Reliable method: set via
  `javascript_tool`, matching the option by text, then dispatch both events:
  `el.value = opt.value; el.dispatchEvent(new Event('input',{bubbles:true}));
  el.dispatchEvent(new Event('change',{bubbles:true}))`.
- **Custom radios.** `document.querySelectorAll('input[type=radio]')` returns
  nothing — the Yes/No controls are custom components. Click them by
  coordinate from a fresh screenshot.
- **Layout shifts after validation errors.** An error message pushes
  everything below it down ~20px, so a batch of pre-computed clicks lands on
  the wrong controls. After any error appears, re-screenshot before clicking.
- **Password-manager extensions** can steal focus and make clicks fail with
  "Cannot access a chrome-extension:// URL". Press Escape and retry.
- **Cascading dropdowns** (State → District → Police Station) load options
  asynchronously; wait ~2s after each selection before reading the next one.

## Step 01 — Passport Type

- Applying for: **Re-issue of Passport** (renewal) — reveals reason list.
- Reason for a passport expiring soon / expired <3y:
  **"Validity Expired Within 3 Years/Due To Expire"**.
- Type: **Normal** or **Tatkal**. VFS USA does process Tatkal re-issue, minors included, using its own Tatkal checklist. Use whichever the user wants.
- Booklet: **36 Pages** unless the user travels heavily (60).

## Step 02 — Applicant Details

- Given Name = first + middle exactly as on passport; Surname separate.
- Aliases / name change: No (unless documents say otherwise).
- DOB as DD/MM/YYYY. Place of Birth = city as printed (e.g. "LONDON").
- "Is your Place of Birth out of India?" Yes → Region/Country dropdown.
- Marital Status: Single for minors.
- **Citizenship of India by: "Descent"** if born abroad to Indian parents;
  "Birth" if born in India.
- Employment: **Not Employed** for minors; Educational qualification:
  **7th Pass Or Less** for young children.
- Parent a government servant: usually No.
- **Non-ECR eligible: Yes for all minors** (also yes for holders with 10th
  pass+ or valid US visa holders — check the "Click here" note if unsure).
- PAN/Voter/Aadhaar and the Aadhaar consent block: leave blank/untouched if
  not applicable.

## Step 03 — Family Details

- Father's and Mother's given/surname split, matching the child's passport
  "legal guardian" page exactly.
- Entering a parent's passport number makes that parent's
  "Nationality, if not Indian" field **mandatory** — type `INDIAN`.
- Parents' passport numbers come from their passport scans; ask if absent.

## Step 04 — Address Details

- "Is your passport printable address out of India?" — **Yes** for US
  residents (they must be able to prove the US address; the address prints on
  the passport). A dialog later asks to confirm eligibility — choose
  "Yes - I am eligible for printing the specified foreign address".
- Printable address: Line 1 house/street, Line 2 city/state, Line 3 ZIP +
  country, plus Region/Country dropdown (see selects quirk).
- **An Indian address is still mandatory** (police verification). Use the
  address printed in the current passport. State → District → Police Station
  are cascading selects; district names are police-commissionerate style
  (e.g. a Hyderabad suburb → State Telangana → District
  "Cyberabad-…" → the local PS). Confirm the police station with
  the user if it isn't obvious.
- Mobile: US number works. E-mail: use the portal account's email.
- **Hidden selects:** the earlier steps' selects stay in the DOM. A JS `querySelectorAll('select')[0]` may hit step 2's country, not this step's. Pick the select by visibility (`offsetParent`), or use `find`/`read_page` refs plus form_input.
- A native alert can pop up after Save and freeze automation. Ask the user to dismiss it.

## Step 05 — Emergency Contact

Name + full address in one field, mobile, email. A parent at the US address
is fine. **Quirk:** the mobile may auto-fill from the account profile and
silently override what you type — check it on the summary page.

## Step 06 — Previous Passport

Passport number, place of issue, date of issue, date of expiry, and **File
Number** (printed on the passport's address page, e.g. a mission code such as `NY…` / `SG…` followed by digits).
Diplomatic/official passport: "Details Not Available / Never Held". Applied
but never issued: No.

## Step 07 — Other Details

Thirteen Yes/No declarations (criminal proceedings, convictions, refusals,
foreign citizenship, emergency certificate returns). All **No** for a normal
renewal. Custom radios — click by coordinate, verify every dot before saving.

## Step 08 — Passport Preview

Shows the data as it will print. Verify against the passport scan, then Save
and Next → "Press OK to continue" dialog.

## Step 09 — Summary + Self Declaration

- `get_page_text` the whole page and diff every field against your extracted
  facts. This is where the emergency-contact override and address-line shifts
  are caught.
- Check **I Agree**, Place = city of signing (US city), Date auto-fills.
- **Get explicit user confirmation before Submit.** Then Submit → "YES - All
  Details are Correct" → success screen with **ARN** (format `26-XXXXXXXXXX`).
  Record it and tell the user.

## Post-submit: photo/signature upload

Applicant Home → ARN row → Upload Recent Photograph/Signature → Continue →
`find` the file input → `file_upload` tool → **Upload Photograph** button →
attachment appears in the table. Repeat with the signature/thumb file via
**Upload Signature**. Photo 630x810 ≤250KB; signature ≤100KB JPEG. A minor who can sign must upload a **signature**, not a thumbprint (see vfs-booking-and-deficiencies.md).

## Post-submit: supporting documents (5-slot limit)

The ARN row → Upload Supporting Documents. Categories: Annexures (sub-categories A–F, which load lazily; read them after a moment), Documents, Others. PDF only, 1 MB or less. **Five uploads in total, including the photo and signature.** Past the limit, Upload shows "Saving Data…" and silently does nothing, so re-open the dialog from **My Application → ⋮ → Upload Supporting Documents** and check the table. Reloading the UploadDocument URL directly loses the ARN context and shows "You have not uploaded any document(s)". Always come in from My Application.

Always print the application form **after** the photo and signature are uploaded.
