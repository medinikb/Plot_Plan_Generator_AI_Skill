# Public distribution and engineering assurance

Version 4.9.1 is a sanitized distribution candidate, not formal information-security or legal clearance.

## Data boundary

Distribute only the generic toolkit, synthetic fixtures, and authorized examples. Keep real surveys, project models, facility inventories, internal drawing references, company identifiers, actual calculation reports, approvals and private benchmark adapters outside this repository. Avoid adding restricted source PDFs, corporate CAD templates, logos, personal data, credentials or project metadata to generated drawings and logs.

## Before publication

- Confirm ownership of the code and permission to distribute it. Obtain applicable employer and third-party rights clearance, including permission for embedded or adapted engineering-rule data. Technical citations are not redistribution licenses.
- Choose a license only after rights and authorization are established. No license has been assigned in this edition.
- Start with a clean repository and new initial commit; do not copy the existing repository's `.git` directory or history. Keep the development repository private, as appropriate, and review its prior public exposure separately. Existing clones, caches and copies may persist.
- Inspect public examples, exported CAD/PDF content and metadata, and commit author/email configuration before publication. Use a GitHub no-reply email if appropriate.
- Rerun regression and disclosure scans on the exact proposed public commit. The supplied automated scan is a limited token/file-type screen; it does not determine confidentiality or permissions.

## Engineering use

This toolkit supports preliminary layout studies and selected engineering checks. It is not a certified engineering design system. Confirm the controlled editions of applicable rules, independent safety review and professional approval for each project. Synthetic example values are not design defaults.

## Repeat the automated screen

```bash
python scripts/public_release_check.py .
python scripts/public_release_check.py . --denylist /path/to/external-private-list.txt
```

Keep the second command's identifier list outside the distribution directory. A nonzero return code indicates findings requiring review. A zero return code only means that the implemented checks found no matches. The scan is not a substitute for manual review of the exact commit and rights clearance.
