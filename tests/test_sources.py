"""Testing the record of which SanMar guides the SDK follows."""

from sanmar_sdk.sources import GUIDES


def test_each_guide_links_to_the_revision_it_names() -> None:
    """A guide's link is to the PDF of the version it states."""
    assert all(guide.url.startswith("https://www.sanmar.com/") and guide.version in guide.url for guide in GUIDES)
