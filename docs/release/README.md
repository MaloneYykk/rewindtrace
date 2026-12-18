# Package publication

GitHub Releases distributes the wheel, source distribution, portable application and checksums. Build from a clean release revision, inspect archive contents, install the wheel offline and test the sdist before attaching assets. Verify downloaded files against independently computed build hashes.

## Publishing an approved version to PyPI

Use the manual [publish workflow](../../.github/workflows/publish.yml) on main. For first publication, sign in to PyPI and register a pending publisher for project `rewindtrace`, owner `MaloneYykk`, repository `rewindtrace`, workflow `publish.yml` and environment `pypi`. [PyPI setup guide](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)

Dispatch with the numeric version and the independently verified SHA-256 digests of the released wheel and source distribution. The GitHub environment restricts deployments to main and requires owner review. Check the inputs against the approved build before approving deployment. The publishing job downloads the two release assets, verifies both digests and uses GitHub OIDC to upload them.

After uploading, compare both PyPI files with the original approved digests. Install the pinned version from the public index in an empty virtual environment outside the checkout and exercise the CLI with a synthetic fixture before updating install instructions.
