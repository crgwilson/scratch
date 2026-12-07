import pytest

from grind75.easy.g14_lc0278_first_bad_version import Solution


@pytest.mark.parametrize(("n", "first_bad"), [(1, 1), (5, 4), (8, 1), (8, 8), (2147483647, 1702766719)])
def test_versions(monkeypatch, n, first_bad):
    calls = 0

    def is_bad(version):
        nonlocal calls
        calls += 1
        assert 1 <= version <= n
        assert calls <= n.bit_length() + 1, "Too many is_bad_version calls"
        return version >= first_bad

    monkeypatch.setattr("grind75.easy.g14_lc0278_first_bad_version.is_bad_version", is_bad)
    assert Solution().first_bad_version(n) == first_bad
