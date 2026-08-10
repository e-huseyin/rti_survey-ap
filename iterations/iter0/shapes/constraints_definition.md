chs:CulturalHeritageProject (→ ProjectShape)

chs:hasSurvey: groups all 40 RTI acquisition sessions (comment on hasSurvey TOCHECK). → sh:minCount 40 or just sh:minCount 1 + class chs:CulturalHeritageSurvey.
One instance only: rm-project:rupe-magna-rti.

chs:CulturalHeritageSurvey (→ SurveyShape)

chs:usesEquipmentConfiguration: exactly 1 chs:EquipmentConfiguration (qualifiedCardinality 1).
chs:hasObservationCollection: exactly 1 chs:ObservationCollection (qualifiedCardinality 1).
chs:isSurveyOn: min 2 arco:ArchaeologicalProperty — comment is stricter: "exactly two": the figure (rm-fig:FXX) and the site (rm-site:rupe-magna). → consider sh:qualifiedValueShape ×2 (one targeting the figure, one sh:hasValue rm-site:rupe-magna).
core:hasAgentRole: exactly 1 core:AgentRole (qualifiedCardinality 1); that role has roapit:withRole "Photographer".
tiapit:startTime / tiapit:endTime: xsd:date (one each, implied).
URI pattern: rm-survey:{sessionID}.

chs:EquipmentConfiguration (→ EquipmentConfigurationShape)

chs:usesEquipment: exactly 2 chs:Hardware (qualifiedCardinality 2) — comment: always rm-equip:rti-dome + rm-equip:fujifilm-xs20. → two sh:hasValue qualified constraints.
a-dd:hasMeasurementCollection: exactly 1 a-dd:MeasurementCollection (qualifiedCardinality 1) grouping 4 exposure measurements (ISO, aperture, shutter speed, focal length).
URI pattern: rm-econf:{sessionID}.

chs:ObservationCollection (→ ObservationCollectionShape)

chs:hasMember: exactly 48 chs:Observation (qualifiedCardinality 48) — one per LED position (6 elevation tiers × 8 azimuth positions).
URI pattern: rm-ocoll:{sessionID}.

chs:Observation (→ ObservationShape)

chs:hasFeatureOfInterest: exactly 1 arco:ArchaeologicalProperty (qualifiedCardinality 1) — comment: all 48 observations in a session share the same feature of interest (cross-node constraint; SPARQL-based constraint if you want to enforce it).
chs:hasResult: exactly 2 results typed a-cd:PhotographicDocumentation (qualifiedCardinality 2) — one JPEG (rm-photo:{basename}-jpg), one RAF raw (rm-photo:{basename}-raw).
URI pattern: rm-obs:{basename}.

a-cd:PhotographicDocumentation (→ PhotoShape)

dct:creator: always rm-agent:huseyin-erdogan (owl:hasValue → sh:hasValue).
dct:rights: always <https://creativecommons.org/licenses/by/4.0/> (owl:hasValue → sh:hasValue).
dct:isPartOf: exactly 1 dcat:Distribution (qualifiedCardinality 1) — JPEG → -jpg distribution; RAF → -raw distribution (conditional, pattern-based).
dct:created: xsd:dateTime (EXIF CreateDate).
dct:format: MIME string, one of "image/jpeg", "image/x-fujifilm-raf", "image/x-ptm" → sh:in.
Carries a-cd:digitalFileName, a-cd:hasCaption (implied min 1 each).
Per-image MeasurementCollection: 3 measurements for JPEG (file size, width, height), 2 for RAF (width, height) — conditional cardinality.

dcat:Dataset (→ DatasetShape)

dct:creator: always rm-agent:huseyin-erdogan (owl:hasValue → sh:hasValue).
dct:license: always CC BY 4.0 (owl:hasValue → sh:hasValue).
dcat:distribution: min 2 (minCardinality 2) — JPEG export + RAF raw; sessions with RTI output have a third (-ptm/-hsh/-bilinear).
dct:spatial: links to rm-site:rupe-magna → sh:hasValue.
dct:identifier: session code, e.g. "RTI-09" → sh:pattern "^RTI-\\d{2}$".
dct:issued: xsd:date.
URI pattern: rm-data:{sessionID}.

dcat:DatasetSeries (→ SeriesShape)

11 series total (F01–F11), one per figure. URI pattern: rm-series:{figureID}.
dct:creator always huseyin-erdogan (from dct:creator comment).

dcat:Distribution (→ DistributionShape)

schema:numberOfItems: xsd:integer; 48 for JPEG and RAF distributions, 1 for PTM → conditional sh:hasValue per distribution type.
URI pattern: rm-dist:{sessionID}-{type}.

core:AgentRole (→ AgentRoleShape)

roapit:isRoleOf: always rm-agent:huseyin-erdogan (owl:hasValue → sh:hasValue).
roapit:withRole: always the literal "Photographer" → sh:hasValue.
URI pattern: rm-role:{sessionID}-photographer.

arco:ArchaeologicalProperty (→ FigureShape / SiteShape)

Figures rm-fig:F01–F11 linked to rm-site:rupe-magna via arco:isPartOf (figure-level: exactly 1).
dct:identifier: figure code, e.g. "F01" → sh:pattern "^F\\d{2}$".
geo:lat, geo:long, geo:alt: xsd:decimal.

a-dd:Measurement (→ MeasurementShape)

a-dd:measurementType: exactly 1 a-dd:MeasurementType (qualifiedCardinality 1) — closed set of 7: iso, f-number, exposure-time, focal-length, file-size, image-width, image-height → sh:in.
muapit:hasMeasurementUnit: exactly 1 muapit:MeasurementUnit (qualifiedCardinality 1) — closed set of 6: iso-sensitivity, f-stop, second, millimetre, megabyte, pixel → sh:in.
muapit:value: xsd:integer for ISO, file-size, image-width, image-height; xsd:decimal for aperture, exposure-time, focal-length → conditional datatype per measurement type (sh:or of pairs, or per-type subshapes).
URI patterns: rm-meas:{sessionID}-{type} (session-level), rm-meas:{basename}-{format}-{type} (image-level).