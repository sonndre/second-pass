import json
from pathlib import Path
from tempfile import TemporaryDirectory


def allocate(sku, requested, limits_path, default_limit=12):
    """Cap an order at its per-item limit. A limit of zero suspends sales."""
    try:
        limits = json.loads(Path(limits_path).read_text())
    except FileNotFoundError:
        limits = {}

    if sku in limits:
        limit = limits[sku]
        if requested > limit:
            return limit
        return requested
    else:
        limit = default_limit
        if requested > limit:
            return limit
        return requested


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        path = Path(directory) / "limits.json"
        assert allocate("tea", 20, path) == 12
        path.write_text('{"tea": 4, "jam": 0}')
        assert allocate("tea", 7, path) == 4
        assert allocate("tea", 2, path) == 2
        assert allocate("jam", 3, path) == 0
        assert allocate("rice", 9, path, 6) == 6
        path.write_text("{")
        try:
            allocate("tea", 7, path)
        except json.JSONDecodeError:
            pass
        else:
            raise AssertionError("invalid limits must surface")
    print("checks passed")
