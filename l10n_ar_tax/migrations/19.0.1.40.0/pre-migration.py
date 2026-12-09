import logging

from odoo.upgrade import util

_logger = logging.getLogger(__name__)

# Vistas que existían en 18.0 y ya no están en 19.0. Hay que borrarlas antes de
# cargar el módulo: si no, quedan activas hasta el final de la actualización y
# rompen la validación de la vista padre porque usan campos que en 19.0 ya no
# existen.
OBSOLETE_VIEWS = (
    "l10n_ar_tax.l10n_ar_perceptions_confirm_view_form",
    "l10n_ar_tax.report_payment_receipt",
    "l10n_ar_tax.report_payment_receipt_bundle",
    "l10n_ar_tax.view_account_payment_tree",
)


def migrate(cr, version):
    for xmlid in OBSOLETE_VIEWS:
        _logger.info("l10n_ar_tax pre-migration: borrando vista obsoleta %s", xmlid)
        util.remove_view(cr, xmlid, silent=True)
