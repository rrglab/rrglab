from identity_layer.namespace import canonicalize_address, is_canonical_address


def test_case_normalizes_to_one_security_handle():
    assert canonicalize_address("KITE") == "@kite"
    assert canonicalize_address("@KITE") == "@kite"


def test_unicode_homoglyph_is_rejected():
    spoof = "@kitе"  # final character is Cyrillic small e
    try:
        canonicalize_address(spoof, require_prefix=True)
    except ValueError as exc:
        assert "ASCII-only" in str(exc)
    else:
        raise AssertionError("Unicode homoglyph handle must fail closed")


def test_fullwidth_unicode_normalizes_before_ascii_check():
    assert canonicalize_address("＠ＫＩＴＥ") == "@kite"


def test_ambiguous_separators_are_rejected():
    for value in ("@kite..pay", "@kite--pay", "@kite__pay"):
        try:
            canonicalize_address(value, require_prefix=True)
        except ValueError:
            pass
        else:
            raise AssertionError(f"ambiguous handle must fail closed: {value}")


def test_canonical_predicate_requires_exact_wire_form():
    assert is_canonical_address("@kite")
    assert not is_canonical_address("@KITE")
    assert not is_canonical_address("kite")
