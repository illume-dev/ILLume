import pytest

def test_import_analytics_engine():
    """Ensure analytics_engine module can be imported without errors."""
    try:
        import analytics_engine
    except Exception as e:
        pytest.fail(f"Import failed: {e}")