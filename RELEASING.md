# Owner release checklist

1. Review all public files for confidential information. Update both plugin
   manifests to the same new version. Keep the previous release SHA handy.
2. Run the checks below from a clean checkout of the candidate commit with
   Python 3.12 and PyYAML 6.0.3 available. Check the push workflow too.

   ```sh
   python3 scripts/validate.py
   python3 -B -m unittest discover -s scripts
   claude plugin validate .
   claude plugin validate plugins/mag-stack
   ```

3. Follow the README in clean profiles. Check both a local checkout and a
   GitHub candidate ref before promoting. Start each client outside the repo.
   Check the actual invocation spelling and ask about a fictional peer conflict,
   then about managing up. Verify the corresponding reference files were used.
   Record client versions, commit, results and any unavailable surfaces.
   Test removal, reinstall and upgrade from the prior release when available.
4. As owner, make the upload from the reviewed commit. Run from the repository
   root with no existing output files. Git archive uses the skills subtree so
   the only top-level directory is magnus.

   ```sh
   git archive --format=zip -o magnus.zip HEAD:plugins/mag-stack/skills magnus
   python3 scripts/validate.py magnus.zip
   shasum -a 256 magnus.zip > magnus.zip.sha256
   ```

5. Check each personal upload independently with the same synthetic scenarios.
   Publish only verified compatibility claims. Promote the tested commit,
   repeat the GitHub install from the default branch and tag that same SHA
   with v followed by the manifest version. Attach the ZIP and checksum to
   the GitHub release. Keep generated assets out of Git.

## Rollback

Keep the rollout in one isolated commit. Rehearse on a disposable branch.
For a faulty release, the owner can withdraw the assets and revert the rollout
on a clean, current main. Set RELEASE_TAG and RELEASE_COMMIT to the affected
tag and full commit SHA. Skip the first command for an unpublished release.

```sh
gh release delete "$RELEASE_TAG" --repo magnus919/mag-stack --yes
git revert --no-edit "$RELEASE_COMMIT"
git push origin main
```

Retain the tag. If there are conflicts, stop with `git revert --abort` and
review intervening edits. Check restored paths and file hashes against the
previous commit. Existing clients retain their installed copies. Follow the
README removal steps or remove personal uploads in each account, then return
to the previous version or standalone skill. Use a new version for a fix.
