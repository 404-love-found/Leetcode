from pathlib import Path as _Path

_target = _Path(__file__).resolve().parent.parent / "lctest.py"
exec(compile(_target.read_text(encoding="utf-8"), str(_target), "exec"), globals())
del _Path, _target
