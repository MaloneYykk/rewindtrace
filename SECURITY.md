# Security and privacy

Treat every stream as untrusted. Use a trusted Python installation and run from a trusted directory. Input must be a regular local file or stdin. Names, arguments, prompts, command text, tool results, and error payloads stay out of reports. A report still exposes activity categories, timing order, counts, exit codes and repeated path aliases. Keep it private until reviewed. Raw input remains in process memory during analysis.

RewindTrace does not execute transcript commands, read referenced paths, restore files, or verify remote effects. It cannot authenticate a log. Resource caps reduce exposure but do not provide sandbox isolation. Do not use the report to authorize automated resets or retries.

For a vulnerability, use the repository's private vulnerability reporting channel when available. Until a private channel is available, withhold sensitive details from public issues. Never send credentials, real transcripts or exploit payloads. Include the version and a minimal sanitized description.
