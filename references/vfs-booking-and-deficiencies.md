# VFS Global (USA → India passport): booking, traps, deficiencies

These notes come from a real minor Tatkal re-issue (late 2026): one VFS rejection, then a successful in-person booking.

## Two submission routes

- **In-person appointment** at a VFS centre. There are 17, including Atlanta, Bellevue WA, Boston, Chicago, Columbus OH and Dallas.
  - This is faster than mail-in and needs no courier or return label.
  - Example: Columbus centre, Suite 130, 100 E Campus View Blvd, Columbus OH 43235. Arrive 15 minutes early. Helpline 1-800-320-9625.
- **Mail-in courier** to the jurisdiction's ICAC (see the jurisdictions reference).
  - Write on the envelope, e.g. "MINOR TATKAL – PASSPORT RE-ISSUANCE".
  - Include a prepaid UPS, USPS or FedEx return label.

## Booking flow (visa.vfsglobal.com/usa/en/eoi)

The user logs in themselves. The steps are: Start New Application → Application Details → Your Details → Book Appointment → Review and Pay.

1. Choose: centre → Consular Category **"Passport Appointment"** → Sub-category **"Passport Re-Issuance"** (or "Fresh Passport").
2. Under Your Details:
   - **Reference Number:** the ARN **without the hyphen** (e.g. `26-1234567890` → `261234567890`). The tooltip says "enter … ARN without including hyphen". With the hyphen you get "Please enter valid Reference number".
   - **Passport Number:** the old passport.
   - **Passport Expiry Date:** if the passport has already expired, the tooltip says "Enter future date". Enter any future date. The real expiry is on the government form.
   - **Contact number:** the greyed "44 / 0123…" values are placeholders. Enter country code `1` and the 10-digit number.
   - **Email:** the same email as the portal account.
3. Payment and confirmation:
   - The user pays. Only the **VFS service charge (about $19)** is paid online. The passport and Tatkal fees are collected at the counter (card or money order, no personal checks).
   - The dashboard then shows "Payment Processing" for a few minutes; tell the user not to refresh.
   - The appointment letter PDF (`EOI<number>.pdf`) shows the date, time, Group URN, ARN and the invoice. File it, print it, and update the checklist.

### Traps

- **Error 401101 "Session Expired or Invalid"**: this appears when VFS is open in more than one tab or browser, including the `services.` host. Close the others, have the user log in again, and use one tab.
- Dropdowns load slowly. Wait 4–5 seconds after each selection before opening the next one.
- WebFetch gets 403 from the `services.vfsglobal.com` pages.
- The checklist PDFs download from `https://www.vfsglobal.com/one-pager/india/united-states-of-america/passport-services/pdf/<file>.pdf`. Their filenames carry dates (e.g. `Checklist-Passport-Re-Issuance-Minor-Tatkal-10.13.26.pdf`). Search for the latest.
- The Passport Seva annexures download from `https://www.passportindia.gov.in/AppOnlineProject/pdf/AnnexureA.pdf` (and B, C, D, …).

### Who attends (minor)

- No VFS checklist states that attendance is mandatory.
- A VFS appointment page, quoted in search results and probably old, says minors need not visit and can be represented by a parent.
- In practice: bring the child, and at least one parent with Annexure D notarized by both parents. Confirm with the helpline if it matters.

## Deficiency notice: what VFS actually rejected

The form is "PPT - Missing Documents/Incomplete Application", returned with the original package. Items circled on a real notice:

| Item | Fix |
|---|---|
| Application form: "re-print with upload photo & sign" | Upload the photo and signature first, then print. Check that page 1 shows both. |
| Signature: "Re-Upload Signature"; the remark said "Thumbprint not accepted as minor providing signature on other documents" | Upload the child's written signature. Use the same style everywhere. |
| Annexure D: "Not Notarized" | Both parents sign in front of the notary, with the notary's seal and date. |
| Original passport missing | Send or carry the **original** old passport. |

Other rows on the notice to pre-empt:
- **Photo:** one physical 35x45 mm photo, the same image as the upload.
- **Change of appearance:** an original signature in ink.
- **Annexure E:** the minor's signature.
- **Parents' passports:** first and last pages.
- **US status:** notarized; online notary is not accepted; check the notary's expiry date.
- **Address proof:** dated within 3 months and matching the application address. A driver's licence with an old address doesn't count.
- **Birth certificate:** must be in English, or a translation is needed.
- **Payment:** a prepaid return label for mail-in.

## Final checklist pattern

Print a plain-text checklist (`lp -o cpi=12 -o lpi=7`). Include:
- a header with the appointment, address, Group Ref, ARN plus passcode, and the old passport's number and expiry
- who must attend
- PENDING items, then READY items, then OPTIONAL/BACKUP (ID copies with old addresses, the old wrong-ARN form marked "do NOT submit")
- notes: pay only against the new ARN; the VFS future-expiry rule; the upload limit reached

Update it as items close, and print it again on request.
