{
    'name': 'MIS Reporting - Bilan et CPC (CGNC Maroc)',
    'version': '18.0.1.0.0',
    'category': 'Accounting/Reporting',
    'summary': "Modèles MIS Builder du Bilan et du CPC au format CGNC, exportables en Excel",
    'description': """
Bilan et CPC (CGNC Maroc) - MIS Builder
=======================================

Fournit deux modèles MIS Builder basés sur le plan comptable marocain (CGNC) :

- **Bilan (CGNC)** : actif (net d'amortissements et provisions) et passif,
  avec ligne de contrôle Actif - Passif.
- **CPC (CGNC)** : produits et charges d'exploitation, financiers,
  non courants, impôts sur les résultats et résultat net,
  avec ligne de contrôle des comptes 6/7 non classés.

Chaque ligne de détail se déplie par compte. Deux rapports prêts à l'emploi
(exercice N et N-1) sont créés dans Comptabilité > Rapports > Rapports MIS.
L'export Excel est fourni nativement par MIS Builder (bouton « Exporter »).
    """,
    'author': 'DeepCode',
    'website': 'https://deeposapps.com',
    'depends': ['mis_builder'],
    'data': [
        'data/mis_report_styles.xml',
        'data/mis_report_bilan.xml',
        'data/mis_report_cpc.xml',
        'data/mis_report_instances.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
