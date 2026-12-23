from flows.extractor.models.business_context import BusinessContext, BusinessIdentity
from flows.extractor.models.rules.missing_fields import find_missing_fields


def test_find_missing_fields_includes_null_leaf_and_nested_paths() -> None:
    context = BusinessContext(
        business_identity=BusinessIdentity(business_name="Acme"),
    )
    missing = find_missing_fields(context)
    assert "business_identity.industry" in missing
    assert "business_identity.business_name" not in missing
    assert "operational_details" in missing or any(
        p.startswith("operational_details") for p in missing
    )