# Package publication

GitHub Releases distributes the wheel, source distribution, portable application and checksums. Build from a clean release revision, inspect archive contents, install the wheel offline and test the sdist before attaching assets. Verify downloaded files against independently computed build hashes.

## Future PyPI publication

The adjacent workflow example is inert. After explicit owner approval, check the package name on PyPI, review the action pin, protect a GitHub environment named `pypi` with a required reviewer and restrict deployments to `main`. Register a PyPI trusted publisher for `MaloneYykk/rewindtrace`, workflow `publish.yml`, environment `pypi`. Use a pending publisher for the first upload. [PyPI trusted publishing](https://docs.pypi.org/trusted-publishers/using-a-publisher/)

Copy the reviewed example to `.github/workflows/publish.yml` only after those controls are in place. Dispatch on main with the approved version and both locally verified SHA-256 digests. Review the inputs before approving the environment. The job only fetches release assets, checks their digests and invokes the pinned publishing action. Verify the resulting PyPI filenames and hashes before changing installation instructions.
