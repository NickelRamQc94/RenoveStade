# Données minimales pour soumettre le concept à une évaluation

## Ce que signifie le contrôle

Le gabarit [`study/evaluation-intake.template.json`](../study/evaluation-intake.template.json) organise les renseignements de base nécessaires pour qu’une équipe puisse décider si une **préfaisabilité indépendante** peut commencer. Le script `tools/evaluation_gate.py` contrôle les champs, les unités pour les valeurs numériques et les liens vers un registre de sources dont le type convient au champ.

Le script ne lit pas le contenu des rapports, n’authentifie pas les URL ou les pièces jointes, ne juge pas les qualifications de l’auteur, ne calcule pas la capacité d’une structure ou d’un sol et ne décide pas qu’un concept est approuvable. Même un formulaire complet signifie uniquement **admissible à un premier examen externe**. La faisabilité et la sécurité exigent des analyses et avis professionnels propres au site.

## Les 20 champs bloquants

Chaque champ doit contenir une valeur concrète décrite avec son périmètre, ses unités si numériques, et au moins une référence du type accepté. « Inconnu », « à confirmer » ou une hypothèse peut être consigné comme tel dans une note, mais ne satisfait pas la preuve nécessaire à une recommandation de faisabilité.

| Champ du gabarit | Donnée minimale attendue | Types de source acceptés par le contrôle |
| --- | --- | --- |
| `decision_question` | Décision précise à éclairer, problème observé et résultat public recherché | `author_brief`, `official_record` |
| `owner_and_operator` | Propriétaire légal, exploitant, décideur et rôles | `official_record` |
| `study_boundary_and_survey` | Emprise, limites, levé daté, système de coordonnées et points de contrôle | `survey`, `official_record` |
| `existing_condition_records` | Rapports d’inspection, dates, éléments examinés et limites d’accès | `professional_report`, `official_record` |
| `structural_configuration_and_loads` | Géométrie, matériaux, chemin des charges, charges existantes et capacité documentée | `professional_report`, `as_built_record` |
| `foundation_configuration` | Type, dimensions et état connu des fondations, y compris les inconnues | `professional_report`, `as_built_record` |
| `geotechnical_profile_and_groundwater` | Stratigraphie et paramètres d’essai, nappe, tassements et limites de validité | `geotechnical_report`, `test_report` |
| `hazardous_materials_inventory` | Inventaire localisé, méthode, état, zones non inspectées et contraintes de travail | `hazardous_materials_report` |
| `utilities_rights_and_access` | Réseaux géoréférencés, propriétaires, servitudes, capacités et accès de maintenance | `utility_record`, `survey`, `official_record` |
| `applicable_code_basis` | Éditions réglementaires, classification d’usage et interprétation confirmées par les professionnels et autorités compétents | `professional_report`, `official_record` |
| `occupancy_and_operational_program` | Usages, effectifs, événements, horaires, charges opérationnelles et continuité de service | `owner_program`, `official_record` |
| `fire_egress_and_accessibility` | Stratégie incendie, évacuation, accès d’urgence, parcours accessibles et hypothèses de foule | `professional_report`, `official_record` |
| `public_realm_circulation` | Plan coté des parcours piétons et transit, mode et exploitant, volumes/vitesses observés, traversées, livraisons, accès d’urgence, opérations hivernales et contrôles de sécurité | `professional_report`, `official_record`, `survey`, `owner_program` |
| `site_climate_and_design_actions` | Sources climatiques et actions de calcul retenues selon code applicable | `professional_report`, `official_record` |
| `alternatives_and_reference_case` | Référence sans projet et options réellement comparées sur le même périmètre | `author_brief`, `professional_report` |
| `envelope_and_materials_performance` | Assemblages complets, fiches, interfaces, vieillissement, feu, humidité et maintenance | `test_report`, `manufacturer_data`, `professional_report` |
| `energy_and_utility_baseline` | Consommations mesurées, période, tarifs et conditions d’exploitation | `utility_record`, `energy_audit` |
| `capital_operating_and_lifecycle_cost` | Quantités, date et devise, classe d’estimation, exclusions, contingence, exploitation et renouvellements | `independent_estimate`, `professional_report` |
| `schedule_and_live_site_constraints` | Travaux autorisés/en cours, jalons, fermetures, accès et interfaces contractuelles | `official_record`, `owner_program` |
| `permits_consultation_and_rights` | Autorisations, responsabilités, consultations requises et engagements documentés | `official_record`, `consultation_record` |

Les « types acceptés » sont seulement des contrôles de forme. Un rapport mal exécuté ou obsolète ne devient pas une preuve adéquate parce qu’il est classé `professional_report`.

## Registre de sources

Chaque élément dans `sources` doit inclure :

- `id` unique et stable, repris dans `source_refs`;
- `title`, `issuer`, date au format `YYYY-MM` ou `YYYY-MM-DD`;
- `locator` vers une URL publique, un document versionné du dépôt ou un identifiant officiel consultable;
- `type` correspondant au type de preuve et au champ cité.

Pour un dépôt public, ne téléverser aucun document confidentiel, plan de sécurité sensible, donnée personnelle ou fichier qui n’est pas autorisé à être publié. Consigner le titre et la référence publique plutôt que copier une pièce protégée.

## Utilisation

1. Dupliquer le gabarit en un nouveau fichier d’étude; garder le gabarit vierge intact.
2. Saisir une donnée seulement si elle est réellement disponible. Ne pas inventer une valeur pour satisfaire le formulaire.
3. Enregistrer ses unités, son état (mesuré, rapporté, estimé, hypothèse), ses limites et sa source.
4. Ajouter une entrée complète au registre `sources`, puis citer son identifiant dans le champ correspondant.
5. Exécuter `python3 tools/evaluation_gate.py study/mon-intake.json`.
6. Résoudre chaque élément bloquant, puis faire vérifier le contenu par le propriétaire et les professionnels compétents.
7. Soumettre le paquet à un examen externe; le contrôle local n’est pas une approbation.

## Lecture des résultats

- **INCOMPLETE** : au moins un champ manque, une référence est absente/inconnue, ou le type déclaré ne convient pas.
- **PACKAGE_COMPLETE_FOR_EXTERNAL_SCREENING** : tous les champs et références passent le contrôle automatique; l’examen professionnel reste entièrement à faire.

Le rapport ne comporte volontairement pas de score « viable » ni de recommandation automatique. Les choix nécessitent la validation des intrants, les calculs des disciplines concernées, l’analyse comparative, les consultations et une revue indépendante.

## Données actuelles du projet

Le gabarit du dépôt contient 20 champs vides et aucun rapport du site. La planche `Écosystème_du_DoeDown_Deck.png` propose un parvis piéton orange, une boucle jaune de transit, des bandes DEL ambre, des vitesses illustrées de 23 et 40 km/h, un service dit gratuit (« OET/INR ») et des commerces. Le jaune décrit le parcours de transit; la planche ne spécifie pas un revêtement d’asphalte jaune. Les vitesses, sigles, mode de transport, séparation des usagers, exploitation, financement et recettes sont à préciser et à vérifier. Il n’existe donc pas encore de base suffisante pour approuver ces éléments, le Sarcophage Bleu, le Doe-Down Deck, la Zone X/Y, une stratégie d’amiante, un toit mobile, un coût ou un calendrier. La prochaine étape crédible est l’obtention autorisée des documents du propriétaire et la constitution d’une équipe de préfaisabilité — pas l’affectation de valeurs supposées.
