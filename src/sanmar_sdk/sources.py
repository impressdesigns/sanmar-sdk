"""The SanMar integration guides this SDK is written against.

SanMar documents its web services, purchase orders, and FTP data files in three PDFs,
revised a few times a year. Behavior the guides contradict themselves on is settled by
SanMar's WSDLs where possible; the rest is listed in the documentation's sources page.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Guide:
    """One revision of a SanMar integration guide."""

    title: str
    version: str
    updated: str
    """The revision date printed on the guide's cover."""
    url: str


WEB_SERVICES_GUIDE = Guide(
    title="SanMar Web Services Integration Guide",
    version="24.7",
    updated="October 2026",
    url="https://www.sanmar.com/medias/sys_master/pdf/h23/h18/35037508108318/SanMar-Web-Services-Integration-Guide-24.7/SanMar-Web-Services-Integration-Guide-24.7.pdf",
)
"""Product, inventory, pricing, invoicing, order status, and packing slip services."""

PURCHASE_ORDER_GUIDE = Guide(
    title="SanMar Purchase Order Integration Guide",
    version="24.6",
    updated="October 2026",
    url="https://www.sanmar.com/medias/sys_master/root/h24/h43/35037507584030/SanMar-Purchase-Order-Integration-Guide-24.6/SanMar-Purchase-Order-Integration-Guide-24.6.pdf",
)
"""Ordering through SanMar's own service, PromoStandards, or order files over SFTP."""

FTP_GUIDE = Guide(
    title="SanMar FTP Integration Guide",
    version="23.7",
    updated="October 2026",
    url="https://www.sanmar.com/medias/sys_master/root/h45/h36/35037507911710/SanMar-FTP-Integration-Guide-v23.7/SanMar-FTP-Integration-Guide-v23.7.pdf",
)
"""The product, inventory, pricing, and order status files on SanMar's SFTP server."""

GUIDES = (WEB_SERVICES_GUIDE, PURCHASE_ORDER_GUIDE, FTP_GUIDE)
