# Rapport d'analyse — Ontologie vs Graphe

_Généré le 2026-05-08 11:23_


- **Ontologie :** `/mnt/c/Users/doccr/Desktop/OntologyTest/culturalheritagesurvey.owl.xml`

- **Graphe :** `/mnt/c/Users/doccr/Desktop/OntologyTest/rupe-magna-final.ttl`


## Résumé

| Indicateur                                             | Nombre | Statut |
|--------------------------------------------------------|--------|--------|
| Ontologie — classes définies                           | 24     | —      |
| Ontologie — propriétés définies                        | 35     | —      |
| Graphe — classes utilisées                             | 27     | —      |
| Graphe — propriétés utilisées                          | 58     | —      |
| Classes de l'ontologie non utilisées dans le graphe    | 18     | ⚠️     |
| Propriétés de l'ontologie non utilisées dans le graphe | 29     | ⚠️     |
| Classes du graphe non déclarées dans l'ontologie       | 14     | ❌      |
| Propriétés du graphe non déclarées dans l'ontologie    | 49     | ❌      |


## 1. Utilisation des termes de l'ontologie dans le graphe

### Classes

| Classe                   | Utilisations |
|--------------------------|--------------|
| Result                   | 2274         |
| Observation              | 1137         |
| ObservationCollection    | 24           |
| EquipmentConfiguration   | 24           |
| CulturalHeritageSurvey   | 24           |
| Hardware                 | 3            |
| CulturalHeritageProject  | 0            |
| arco:CulturalProperty    | 0            |
| Claim                    | 0            |
| Equipment                | 0            |
| Method                   | 0            |
| dul:Description          | 0            |
| Interpretation           | 0            |
| dul:Collection           | 0            |
| Software                 | 0            |
| TemporalEntity           | 0            |
| Sampling                 | 0            |
| e-rih:ObservableProperty | 0            |
| FeatureOfInterest        | 0            |
| a-cd:Survey              | 0            |
| AgentRole                | 0            |
| dul:Situation            | 0            |
| Sample                   | 0            |
| CulturalProperty         | 0            |


### Propriétés

| Propriété                    | Utilisations |
|------------------------------|--------------|
| hasResult                    | 2274         |
| hasMember                    | 1149         |
| hasFeatureOfInterest         | 1139         |
| usesEquipment                | 48           |
| usesEquipmentConfiguration   | 24           |
| hasObservationCollection     | 24           |
| isProducedBy                 | 0            |
| hasSurvey                    | 0            |
| isSamplingOf                 | 0            |
| isFeatureOfInterestOf        | 0            |
| hasSample                    | 0            |
| hasObservation               | 0            |
| isPartOf                     | 0            |
| e-rih:hasObservableProperty  | 0            |
| isObservationOf              | 0            |
| hasInterpretation            | 0            |
| isSupportedBy                | 0            |
| hasObervableProperty         | 0            |
| supports                     | 0            |
| isEquipmentConfigurationOf   | 0            |
| hasSampling                  | 0            |
| isSurveyOf                   | 0            |
| isObservationCollectionOf    | 0            |
| isMemberOf                   | 0            |
| isObservablePropertyOf       | 0            |
| isResultOf                   | 0            |
| isInterpretationOf           | 0            |
| usesMethod                   | 0            |
| isEquipmentUsedIn            | 0            |
| isBasisFor                   | 0            |
| hasSurveyOn                  | 0            |
| basedOn                      | 0            |
| produces                     | 0            |
| isSurveyOn                   | 0            |
| e-rih:isObservablePropertyOf | 0            |


## 2. Termes de l'ontologie non utilisés dans le graphe

### Classes non utilisées (18)

| Classe                   |
|--------------------------|
| AgentRole                |
| Claim                    |
| CulturalHeritageProject  |
| CulturalProperty         |
| Equipment                |
| FeatureOfInterest        |
| Interpretation           |
| Method                   |
| Sample                   |
| Sampling                 |
| Software                 |
| TemporalEntity           |
| a-cd:Survey              |
| arco:CulturalProperty    |
| dul:Collection           |
| dul:Description          |
| dul:Situation            |
| e-rih:ObservableProperty |


### Propriétés non utilisées (29)

| Propriété                    |
|------------------------------|
| basedOn                      |
| e-rih:hasObservableProperty  |
| e-rih:isObservablePropertyOf |
| hasInterpretation            |
| hasObervableProperty         |
| hasObservation               |
| hasSample                    |
| hasSampling                  |
| hasSurvey                    |
| hasSurveyOn                  |
| isBasisFor                   |
| isEquipmentConfigurationOf   |
| isEquipmentUsedIn            |
| isFeatureOfInterestOf        |
| isInterpretationOf           |
| isMemberOf                   |
| isObservablePropertyOf       |
| isObservationCollectionOf    |
| isObservationOf              |
| isPartOf                     |
| isProducedBy                 |
| isResultOf                   |
| isSamplingOf                 |
| isSupportedBy                |
| isSurveyOf                   |
| isSurveyOn                   |
| produces                     |
| supports                     |
| usesMethod                   |


## 3. Termes du graphe non déclarés dans l'ontologie

> Les vocabulaires standards (RDF, RDFS, OWL, SKOS, XSD) sont exclus.


### Classes non déclarées (14)

| Classe                            | Utilisations |
|-----------------------------------|--------------|
| a-dd:Measurement                  | 5805         |
| a-dd:MeasurementCollection        | 2304         |
| a-cd:PhotographicDocumentation    | 2274         |
| dcat:Distribution                 | 54           |
| a-cd:PhotoInterpretationRendering | 24           |
| dcat:Dataset                      | 24           |
| core:AgentRole                    | 24           |
| arco:ArchaeologicalProperty       | 12           |
| a-dd:MeasurementType              | 11           |
| dcat:DatasetSeries                | 11           |
| muapit:MeasurementUnit            | 6            |
| geo:Geometry                      | 6            |
| core:Agent                        | 1            |
| foaf:Person                       | 1            |


### Propriétés non déclarées (49)

| Propriété                                                         | Utilisations |
|-------------------------------------------------------------------|--------------|
| muapit:value                                                      | 5814         |
| a-dd:hasMeasurement                                               | 5805         |
| a-dd:measurementType                                              | 5781         |
| muapit:hasMeasurementUnit                                         | 5781         |
| dcterms:format                                                    | 2328         |
| dcterms:creator                                                   | 2316         |
| a-dd:hasMeasurementCollection                                     | 2304         |
| dcterms:isPartOf                                                  | 2298         |
| a-cd:hasCaption                                                   | 2298         |
| dcterms:created                                                   | 2280         |
| dcterms:rights                                                    | 2274         |
| a-cd:digitalFileName                                              | 2274         |
| dcterms:title                                                     | 90           |
| dcterms:description                                               | 55           |
| dcat:distribution                                                 | 54           |
| schema:numberOfItems                                              | 49           |
| a-cd:isSurveyOn                                                   | 48           |
| dcterms:license                                                   | 42           |
| dcat:seriesMember                                                 | 40           |
| dcterms:identifier                                                | 35           |
| dcterms:spatial                                                   | 30           |
| dcterms:issued                                                    | 30           |
| http://www.ontologydesignpatterns.org/ont/ro/roapit.owl#withRole  | 24           |
| dcat:mediaType                                                    | 24           |
| http://www.ontologydesignpatterns.org/ont/ti/tiapit.owl#endTime   | 24           |
| http://www.ontologydesignpatterns.org/ont/ti/tiapit.owl#startTime | 24           |
| http://www.ontologydesignpatterns.org/ont/ro/roapit.owl#isRoleOf  | 24           |
| core:hasAgentRole                                                 | 24           |
| dcat:inSeries                                                     | 24           |
| a-dd:hasMeasurementType                                           | 24           |
| arco:isPartOf                                                     | 11           |
| geo:asWKT                                                         | 6            |
| schema:identifier                                                 | 1            |
| schema:addressRegion                                              | 1            |
| geo1:lat                                                          | 1            |
| geo1:long                                                         | 1            |
| foaf:mbox                                                         | 1            |
| schema:brand                                                      | 1            |
| foaf:name                                                         | 1            |
| schema:width                                                      | 1            |
| schema:affiliation                                                | 1            |
| schema:addressCountry                                             | 1            |
| schema:jobTitle                                                   | 1            |
| schema:version                                                    | 1            |
| schema:addressLocality                                            | 1            |
| dcterms:type                                                      | 1            |
| geo1:alt                                                          | 1            |
| schema:model                                                      | 1            |
| foaf:page                                                         | 1            |

