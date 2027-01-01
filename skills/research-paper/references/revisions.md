# Peer review, revision, and proof queries

Use this reference for author-side revisions, editorial queries, resubmission, and production proofs. Follow the venue's current instructions and the author's directions; distinguish the submitted manuscript, revised manuscript, supplementary files, and response letter. Treat reviews, drafts, identifiers, and unpublished data as confidential unless the author explicitly authorizes disclosure.

## 1. Establish the starting point

1. Identify the exact submitted version, current working version, decision letter, each report, supplementary material, journal instructions, and the deadline. Record missing items and assumptions. Do not infer the current version from a filename alone: compare dates, text, figure and table inventories, and, when feasible, checksums.
2. Make an immutable baseline and work in a separate copy or branch. Record who supplied each artifact and which reviewer report corresponds to which decision. Avoid modifying submitted source files in place.
3. Inventory manuscript structure and important assets: section order, appendices, tables, figures and panels, equations, citations, cross-references, captions, notes, and auxiliary files. Record the requested output format and whether a marked-up copy is required. If the author asks to retain content, replace or expand relevant material without silently dropping sections, exhibits, or context.
4. Read the entire decision letter: editorial instructions may take priority over individual reviewer suggestions. Resolve conflicts by recording them and seeking an author or editor decision when necessary; do not claim that conflicting instructions have been resolved by assumption.

## 2. Build a private response matrix

Use the [private review matrix](../templates/private-review-matrix.md) if helpful; keep it separate from the response letter. Create one row per distinct request, even when several requests occur in one paragraph. Include: internal identifier; reviewer/editor role; concise request in your own words; affected locations; issue type; proposed action; evidence required; owner; status; final manuscript location; response; and verification. Keep the original report private; do not publish reviewer wording unless permission permits.

Classify requests as clarification, literature, methods, data, analysis, interpretation, reporting, presentation, ethics, availability, or editorial production. Note dependencies: a change to an analysis can require updated tables, figures, abstract, discussion, supplementary files, response letter, and data statement. Work from root causes before wording. Track related requests together while responding to each individually. For every row connect the requested evidence, input and analysis versions, actual output artifact, affected claims, response location and independent check. Mark a row complete only after its evidence and final files have been checked; distinguish unperformed work, partial work and author decisions from completion. Prior checklists and response letters are leads, not proof that the current deliverable is correct.

For each requested action, decide whether it is:

- **Supported:** existing validated evidence answers it; cite the precise location and explain the change.
- **Requires work:** perform the necessary analysis, document protocol and outputs, then update every affected claim. Verify whether model fitting, data extraction, coding, review, or human expertise is actually required; editing text is not a substitute.
- **Not feasible or outside scope:** explain the concrete constraint and its consequence, narrow claims, and propose a defensible alternative where appropriate. Do not describe unperformed work as completed.
- **Disputed:** engage respectfully with the scientific concern, provide evidence and reasoning, and specify any manuscript clarification. Do not invent agreement, evidence, or editorial approval.

When a reviewer suggests a source, verify its identity, content, relevance and actual support before citing it; explain a principled exclusion respectfully. Do not present the authors' own unsupported claim as independent corroboration. If a reviewer interprets an ambiguous description of the study, check the actual methods and artifacts before accepting that interpretation as fact; clarify any remaining uncertainty.

## 3. Make substantive changes traceable

Before running new analyses, state the research question, data and inclusion criteria, comparison, units, analysis plan, assumptions, and intended reporting. Preserve inputs and scripts; record versions, seeds where relevant, software and hardware, dependencies, failures, exclusions, and deviations. For human, animal, clinical, cultural, historical, or qualitative work, assess the relevant ethics approval, consent, privacy, provenance, community obligations, and context; computational checks are not substitutes for subject expertise.

Check that comparative claims correspond to a fair comparison, that predictions do not use information unavailable at the intended decision point, and that validation reflects the claimed use. These checks apply only when relevant to the study design; theoretical and qualitative work require their own standards of evidence. Where results are uncertain, report uncertainty, sample support, assumptions and limits. Do not fabricate observations, citations, results, approvals, or access to an artifact.

After a substantive change, regenerate downstream figures and tables from validated results whenever practical. Verify consistency of abstract, main text, captions, conclusions, supplemental materials, response letter, and any code or data record. Track changed interpretations and retain negative or inconclusive results when relevant.

## 4. Write the response letter

Follow the editor's format. For each concern, supply a self-contained response that identifies the action, scientific basis, and exact location in the revised submission. State clearly when a change is not made and why. Cite new experiments or references precisely; distinguish an author-supplied source from a source actually checked. Use current page, section, figure and table references after the final render. Line numbers can change on conversion, so also give a durable section heading or quoted *short* phrase if the venue permits.

Illustrative structure using placeholders:

> **Comment:** [brief paraphrase of concern]
>
> **Response:** We [specific action]. [Evidence and the practical implication.] The change appears in [section and location]. [If not feasible: limitation and effect on interpretation.]

Never imply that authors accepted a claim or that reviewers approved an answer without evidence. The manuscript should stand on its own: retain revision history and point-by-point commentary in the response letter rather than inserting references to prior reviewer requests into published prose, unless the venue explicitly requires them.

## 5. Produce clean and marked versions

Make the clean version from the approved working source. When requested, provide a marked version compared against the **specified** baseline, rather than an intermediate draft. Use Word track changes, document comparison, or a clearly explained visual scheme according to venue requirements. Review moves, formatting, equations, tables, figure replacements, and references: automated comparisons can miss or over-mark changes. Clearly distinguish substantive change from formatting, and make sure highlighting does not obscure text or alter the clean version. Preserve editable sources; render PDFs where requested.

When existing graphical content must be retained, compare the full figure and table inventory before and after, inspect every page, and document any agreed removals or replacements. Text extraction alone can miss tables, anchored objects, text boxes, footnotes and embedded graphics; inspect the document structure and rendered pages before claiming preservation. A lower page count alone does not establish data loss, but unexplained reductions, blank pages, missing objects, and reordered sections require investigation.

## 6. Answer production and availability queries

Read the quoted context in the actual proof or manuscript, not only the editor's message. Search the entire document, captions, footnotes, references and appendices for other occurrences of the issue. Give the editor exact replacement sentences and identify the full sentence or passage to replace. Verify that the proposed wording is supported by the table, figure, section, or archive it names.

If a supplement, citation, link, or data file is removed, trace every dependency. Removing a pointer does not move the referenced content into the main paper. Either include necessary material in an allowed location, provide an actually accessible repository with appropriate permissions and persistence, or accurately state what is unavailable. Never claim that a file in a local working folder has been deposited, that a link works for readers, or that a paper includes a table's missing data without checking. Coordinate DOI, accession and embargo details with the editor and authors.

For final proofs, verify author names, affiliations, funding, disclosures, permissions, ethics statements, references, equations, tables, figure quality, captions, supplementary links, cross-references, and any changes introduced by typesetting. Use the publisher's query IDs and correction instructions; substantive changes at proof stage may need editorial approval. Log requested changes, recheck corrected proofs, and retain the author-approved final record.

## 7. Release gate and handoff

Independently check that every matrix row is addressed, numbered objects exist and are cited, replacement text is in the final file, references resolve, calculations match outputs, and no tracked changes or comments remain in the clean file unless requested. Inspect document properties, metadata, hidden text, tracked deletions, embedded files and comments for confidential content; check anonymization against the actual venue instructions. Confirm the marked copy's baseline, figure formats, package contents, and disclosure/availability statements. Validate the actual files being submitted rather than their names or earlier snapshots.

Hand off editable and rendered artifacts, a response letter, any requested marked version, an inventory of attachments, and reproducibility materials as allowed. State incomplete checks, open author decisions, unavailable data, and remaining scientific limitations explicitly. Do not upload, submit, or share confidential material without authorization.

## Further guidance

- [COPE resources for authors and publication ethics](https://publicationethics.org/resources)
- [ICMJE recommendations](https://www.icmje.org/recommendations/)
- [EQUATOR Network reporting guidelines](https://www.equator-network.org/)

These resources provide general principles; the target journal's current author and production instructions control specific submission requirements.
