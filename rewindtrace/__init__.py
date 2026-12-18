from .analysis import summarize
from .codex import InvalidStream, parse

__version__ = "0.1.0"


def audit(source, since=1):
    stream = parse(source)
    if not 1 <= since <= stream.last:
        raise InvalidStream("Boundary outside input")
    return summarize(stream, since)
