# RenoveStade

**Proposition citoyenne de préfaisabilité** pour le Stade olympique de Montréal. Le dossier rassemble le Sarcophage Bleu, le principe de confinement inspiré du Nouveau Confinement Sûr de Tchernobyl, le Doe-Down Deck, le corridor de réseaux X/Y, l’hypothèse d’un rachat ou d’une maîtrise publique accrue, et une méthode d’étude par étapes.

> **Statut : concept à étudier, non certifié.** Ce dépôt n’est ni une expertise d’ingénierie, ni une proposition approuvée par le Parc olympique ou un gouvernement. Les matériaux, charges, coûts, échéanciers, performances, propriété des actifs et affirmations d’actualité restent à vérifier par des professionnels compétents et des sources traçables.

## Le concept en bref

- **Sarcophage Bleu** : une enveloppe extérieure de confinement et de protection, imaginée avec une géométrie rectangulaire, une finition sombre et des liserés bleus. L’encapsulation de matériaux existants, dont l’amiante si elle est présente, est une hypothèse conditionnelle à l’inventaire, à la réglementation et à l’analyse des risques — pas une autorisation de les laisser en place.
- **Doe-Down Deck / Root & Tree** : une plateforme et une stratigraphie découplées de l’ouvrage existant, avec transfert de charges à étudier plutôt qu’à présumer. Le vocabulaire « racines » désigne une intuition de répartition et de soutien, non une solution de fondation calculée.
- **Zone X/Y** : un corridor coordonné pour réseaux, accès techniques et interventions, afin de réduire les excavations répétées et les conflits avec le parvis.
- **Rachat / maîtrise publique** : une option de gouvernance à définir. L’étude doit d’abord identifier l’actif, le droit, le contrat ou la concession visés, le propriétaire actuel, les coûts, les obligations et les solutions autres qu’un rachat.
- **« Logique Tchernobyl »** : analogie fonctionnelle avec le confinement passif et la gestion contrôlée d’un site complexe. Le Stade n’est pas un site nucléaire; le Nouveau Confinement Sûr n’est pas un plan de conception à recopier.
- **Parvis et usages** : accessibilité universelle, déneigement, eaux de fonte, usages événementiels, sécurité, voies de transit et liaison numérique sont à traiter comme exigences de conception.

## Dossier

1. [Vision complète et périmètre](docs/01-vision-complete.md)
2. [Sarcophage Bleu et principe de confinement](docs/02-sarcophage-bleu.md)
3. [Doe-Down Deck et corridor X/Y](docs/03-doe-down-deck-zone-xy.md)
4. [Rachat, gouvernance et options publiques](docs/04-rachat-gouvernance.md)
5. [Programme de préfaisabilité et critères de décision](docs/05-programme-etude.md)
6. [Registre des affirmations, preuves et sources](docs/06-registre-preuves.md)
7. [Cadre de souveraineté et coalition civique](docs/07-souverainete-coalition.md)
8. [Annexe technique reçue — à vérifier](docs/08-annexe-technique-a-verifier.md)
9. [Base de conception et plan de travail interdisciplinaire](docs/09-base-conception-et-plan-travail.md)
10. [Données minimales et contrôle d’admissibilité à l’évaluation](docs/10-donnees-minimales-evaluation.md)
11. [Audit des dessins, PDF et contradictions](docs/11-audit-dessins-et-versions.md)
12. [Vision d'expérience visiteur et accueil international](docs/12-vision-experience-internationale.md)

## Outil exécutable

Python 3 suffit; aucune dépendance externe n’est requise.

```sh
python3 tools/readiness.py
python3 tools/evaluation_gate.py
python3 tools/thermal_screen.py study/examples/thermal-screening.json
python3 -m unittest discover -s tests
```

L’outil lit [`study/readiness.json`](study/readiness.json) et calcule l’avancement documentaire des critères. Il ne calcule pas la sécurité structurale, ne vérifie pas la validité des pièces justificatives et ne constitue pas une certification. Un critère ne compte comme « accepté » que si son statut est `accepted` et qu’une référence de preuve est inscrite.

Le calculateur thermique estime les pertes de chaleur par transmission d’une paroi plane à partir des couches saisies et des degrés-jours. Son fichier d’exemple est synthétique, pas une donnée du Stade. Pour des entrées de projet, le fichier doit associer les principales données et chaque couche à une référence de source; le programme vérifie la traçabilité inscrite, pas l’authenticité de la source. Le calcul ignore notamment les ponts thermiques, les infiltrations, la ventilation, les gains solaires et internes, les systèmes mécaniques, l’humidité et l’exploitation; il sert uniquement à vérifier une hypothèse de calcul.

Le [gabarit d’admission d’évaluation](study/evaluation-intake.template.json) et `tools/evaluation_gate.py` contrôlent si les données minimales et des références de types appropriés sont inscrites pour un premier examen externe. Le résultat « package complete » signifie seulement que le formulaire passe ce contrôle de complétude, jamais que les sources sont authentiques ou que le projet est viable, sûr ou approuvé. Le formulaire de base reste volontairement vide tant que des pièces propres au site ne sont pas fournies.

Les nouveaux PDF ajoutés par l’auteur sont des pages rasterisées sans couche de texte exploitable; voir l’[audit des dessins et versions](docs/11-audit-dessins-et-versions.md) pour les variantes, incohérences, affirmations à retirer et limites de l’OCR.

## État initial

Les critères sont ouverts; aucune étude indépendante, aucun inventaire de matières dangereuses, aucun relevé « tel que construit », aucun chiffrage comparatif et aucune autorisation ne sont fournis dans le dépôt. Les dates et chiffres de chantier mentionnés dans le dossier transmis par l’auteur sont conservés comme éléments à vérifier, pas comme faits établis ici.

## Contributions et prudence

Les corrections de fond doivent distinguer explicitement **idée**, **hypothèse**, **donnée vérifiée**, **avis professionnel** et **décision publique**. Ne téléversez pas de plans non publics, de données personnelles ou de documents confidentiels sans autorisation.
