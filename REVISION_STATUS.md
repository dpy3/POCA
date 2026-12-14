# POCA v0.2.6 maintenance scope

## Version relationship

This documentation and packaging revision is based on [POCA v0.2.5](https://github.com/dpy3/POCA/tree/v0.2.5), commit `e240935a4893b1bf2880ffd443fb9b3db7348160`. A version label in this file identifies the intended file set; it does not attest to publication or a fresh-clone test. Consult the repository tags for public availability.

The [Zenodo data record](https://doi.org/10.5281/zenodo.25182627) is the v0.2.5 research dataset. Its DOI is not a software DOI. Author-generated data are covered by [CC BY 4.0](DATA_LICENSE.txt), author-owned software and documentation by [MIT](LICENSE.txt). Third-party source archives are excluded.

## Changes since v0.2.5

- Documents the two-stage CLI, adapter inputs, custom graphs and interpretation of legacy labels. Distinguishes the runner comparison from a requested observer check.
- Separates archived-file verification from the optional live integration and supplies dependency pins for new runs. The original NumPy version was not recorded.
- Clarifies the archived figure sources and the scope of the v1 verifier contract. Updates the file inventory and removes obsolete publication and submission checklists.

The implementation, tests, machine-readable contracts, examples, validation data and figure assets are unchanged from the baseline. The 36 unit tests and the archived example are not new experiments. The example shows a local budget PASS blocked by VO under the supplied policy. The FSDC L/T/R incremental-value label remains INDETERMINATE: the supplied case records lack a prespecified decision rule.

## Checking a copy

Use [the README](README.md) for commands and expected statuses. [RELEASE_MANIFEST.txt](RELEASE_MANIFEST.txt) covers tracked files other than itself. Compare the listed canonical sizes and SHA-256 values with the files in the copy under review. The older baseline manifest is historical, not the inventory for this tree. Matching a manifest does not authenticate its origin.
