# GitHub and Zenodo release

## Reviewer access

Keep the GitHub working repository private while using the anonymous review copy. A repository URL, account profile, commit history or release can reveal authorship. The review ZIP contains no Git history. Do not copy personal Git configuration into the package.

1. In Zenodo, start a new deposit, select resource type **Software**, and upload the release ZIP. Enter the review metadata below and save the record as a draft.
2. Open **Share → Links**, choose **Can preview draft**, create a secret link, and open it in a signed-out window. Inspect the landing page and every visible metadata field for identifying information before adding the link to the manuscript or submitting it to the editor. Anyone with the secret link may be able to preview the files, so do not treat it as suitable for restricted data.
3. Keep the record in draft during anonymized review. Use the verified draft preview URL for access during review.

| Zenodo field | Review value |
|---|---|
| Resource type | Software |
| Title | Uncertainty-Aware Backorder and Stockout Risk Prediction: Reproducibility Package |
| Creator | Anonymous |
| Version | 1.0.0 |
| Description | Standalone implementation and published-exhibit evidence from Predict Product Backorders and FreshRetailNet-50K for seven research questions. Includes 21 figures, seven original tables, four supporting tables, the archived FULL protocol, and reproduction instructions. |
| Keywords | stockout prediction; backorder prediction; uncertainty quantification; selective prediction |
| Affiliations, ORCID, funding, public GitHub URL | Omit for the anonymous draft. |
| Rights | Follow the rights statement in this package. Confirm the software licence before publishing. |

[Zenodo secret-link instructions](https://help.zenodo.org/docs/share/link-sharing/)

Suggested manuscript wording once the preview link exists

> The standalone notebook, reproduction instructions, and selected aggregate evidence are available in the anonymous reviewer deposit [insert verified Zenodo preview link]. The underlying datasets are obtained from their respective providers.

## Public release and DOI

1. Confirm the release scope and software licence. Add the approved software licence file and update `RIGHTS.md`. Replace the anonymous citation author with the correct creator details. Add the correct public URL to the citation metadata when available.
2. Push the contents of the package root to the intended GitHub repository. Verify that only intended files are tracked, then make the repository public when permitted and tag the release `v1.0.0`.
3. Update the existing Zenodo draft with the real creator names, affiliations and any valid ORCIDs. Upload the final versioned release archive and add the GitHub release URL as a related link. Review the record and publish it when approved. Use the version-specific DOI in the manuscript for the exact release.
4. For this manual-deposit workflow, avoid enabling automatic Zenodo archiving of the same GitHub release. Update public GitHub citation details with the resulting DOI. Reserve a DOI within the manual draft if you need to insert it before publication. A reserved DOI resolves after the record is published.

[Zenodo DOI reservation instructions](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/)
