# Releasing Praxevant

Praxevant is developed in the private working repository, `Niizuki/Praxevant-dev`, and published to the public repository, [`Niizuki/Praxevant`](https://github.com/Niizuki/Praxevant), as one commit per release. A small wording change to the front page may also go out between releases, when the owner asks for it: a commit that changes only `README.md`, with no new version or tag. The [composition decision](decisions/repository-composition.md#licence-and-publication) records why.

1. **Measure.** Run at least a minimal round of the [adoption trials](../trials/README.md#size) on the revision to release, and record it in [the audits](audits/README.md).
2. **Cut the release** in the working repository, in one pull request: the version in the [README](../README.md) and then, with [`tools/last_changed.py`](../tools/last_changed.py), the *Last changed* column of its pillar tables, the target and pillar versions in the [self-adoption record](adoption.md), the `## Unreleased` section of the [changelog](../CHANGELOG.md) renamed to `## <version> · <date>` with its pillar inventory, compatibility notes and verification scope, the per-file deltas in the [identifier migration map](id-migration.md), and the version in the [skill](../skills/praxevant/SKILL.md) and in the examples that name it, which `git grep` for the old version finds. Merge it, then tag the merge commit `v<version>`.
3. **Publish** the tagged tree to the public repository, under GitHub's noreply address, set on the command itself so that no global Git identity enters the public history:

   ```bash
   git clone https://github.com/Niizuki/Praxevant.git public
   git -C public fetch --no-tags <working clone> refs/tags/v<version>
   git -C public read-tree -u --reset FETCH_HEAD
   git -C public -c user.name=Niizuki -c user.email=22656344+Niizuki@users.noreply.github.com \
     commit -m "Praxevant <version>"
   test "$(git -C public rev-parse HEAD^{tree})" = "$(git -C <working clone> rev-parse v<version>^{tree})"
   git -C public tag v<version>
   git -C public push origin main v<version>
   ```

   The new commit takes the tag's tree as it is, file modes included, and the check confirms it; the push carries only that commit and its files, never the working history fetched beside it, so push only `main` and the tag. Unpacking an archive instead lost the executable bit on Windows, as in 0.2.1, whose four trial scripts are not executable in the public repository. Then create the release on the public repository from the tag, with the changelog section as its notes.
4. **Bring contributions back.** Apply an accepted public pull request in the working repository with its contributor as the author, and close the public pull request with a comment naming the release that will carry it.

Adopters pin the public release commit. Each release is a commit in the public history, so [`compare_installed.py`](../modules/invariant/tools/compare_installed.py) can compare any two releases from a public clone.
