"""JSON files a resumed run trusts are written whole or not at all: to a temporary file in the same folder, then
renamed over the target (atomic on one file system), so a run killed mid-write never leaves a truncated file that
would fail that repository on every resume."""
import json
import os
import tempfile


def dump(obj, path, **kw):
    d = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(prefix='.' + os.path.basename(path) + '.', suffix='.tmp', dir=d)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(obj, f, **kw)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise
