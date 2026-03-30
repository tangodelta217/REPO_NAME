# Dataset Priority Ranking

## Ranking Logic

La prioridad del repo combina:

- compatibilidad con el canon `AL + cycloplegic SER + provenance`;
- riqueza longitudinal real;
- valor para priors e inferencia por regímenes;
- claridad de acceso;
- utilidad para benchmarking de tratamiento o validación externa.

Los rankings de este documento son decisiones de diseño del repo, no hechos clínicos.

## Priority Sync Manifest

<!-- PRIORITY_SYNC_MANIFEST_START -->
{
  "lane_open_priority": [
    "gtes_derived_open_physiological_growth"
  ],
  "lane_real_world_priority": [
    "aces_anyang_childhood_eye_study",
    "generation_r_rotterdam_cohort",
    "dims_36m_open_raw_target",
    "mass_spain_collaboration_target",
    "scorm_singapore_myopia_cohort",
    "blink_bifocal_lenses_in_nearsighted_kids",
    "roam_oct_longitudinal",
    "real_study"
  ],
  "executive_target": "aces_anyang_childhood_eye_study"
}
<!-- PRIORITY_SYNC_MANIFEST_END -->

## Lane 1: Immediate Open / Low-Friction

### 1. GTES-derived open physiological growth dataset

Razón:

- es el único target de esta pasada que puedo tratar como abierto sin tocar datos privados;
- sirve para fijar priors fisiológicos y contracts de adapter;
- no requiere negociación de acceso.

Limitación:

- no sustituye una cohorte real longitudinal paciente-nivel;
- no sirve como treatment benchmarking.

## Lane 2: Real-World Acquisition Priority

### 1. ACES / Anyang Childhood Eye Study

Por qué primero:

- AL, cycloplegic SER y corneal data sí;
- longitudinalidad fuerte;
- valor alto para priors, onset/premyopia y external validation;
- mejor equilibrio actual entre riqueza canónica y plausibilidad de acceso `on_request`.
- el repo ya quedó preparado con adapter placeholder + schema placeholder, así que el siguiente bloqueo real es permiso de acceso, no trabajo de plumbing interno.

### 2. Generation R

Por qué segundo:

- mejor target europeo de historia natural y colaboración formalmente publicada encontrado en esta pasada;
- AL, cycloplegic SER y corneal data visibles;
- muy útil para onset/premyopia, priors y transportabilidad externa;
- no sustituye cohorts terapéuticas, pero sí reduce el mayor hueco europeo actual del repo.
- el repo queda ahora con plan + schema + placeholder de validación, pero sin sobreafirmar un mapping canónico todavía no justificado.

### 3. DIMS 36-month target

Por qué tercero:

- excelente para benchmarking terapéutico;
- longitudinal y con AL + cycloplegic SER;
- tratamiento y switch bien estructurados;
- pero en esta pasada no quedó verificada una liberación pública raw de 36 meses.

### 4. MASS Spain

Por qué cuarto:

- tratamiento y provenance mucho más ricos que ACES;
- AL y cycloplegic SER disponibles;
- muy atractivo para benchmarking terapéutico y validación model-conditioned, especialmente en España;
- pero la vía realista es colaboración, no acceso abierto.

### 5. SCORM

Por qué quinto:

- cohorte natural-history muy fuerte con variables canónicas bien visibles en fuentes primarias;
- el principal problema no es el fenotipo ocular sino la ruta de acceso, que sigue `unknown`.

### 6. BLINK

Por qué sexto:

- RCT terapéutica muy útil para stress tests, benchmarking y falsificación model-conditioned;
- la ruta de acceso y la claridad de K/corneal siguen por detrás de DIMS o MASS.

### 7. ROAM

Por qué séptimo:

- gran valor para multimodal restriction y OCT;
- debilidad importante para el canon porque no quedó soportado un canal SER ciclopléjico canónico.

### 8. REAL Study

Por qué octavo:

- estratégico para una futura validación externa en EE. UU.;
- hoy sigue siendo más un pipeline emergente que una cohorte madura lista para ingestión.

## Executive Recommendation

Si el proyecto solo puede perseguir **una** cohorte real primero, debería buscar **ACES**.

Motivo ejecutivo:

- es la mejor combinación actual de `AL + cycloplegic SER + longitudinalidad + utilidad para priors/external validation`;
- permite validar el bridge clínico del repo sin depender todavía de negociación terapéutica compleja;
- deja `Generation R` como segundo frente natural-history europeo;
- deja `MASS` y `DIMS` como segundo frente específico para benchmarking de tratamiento.

## Suggested Next Real-World Steps

1. Preparar adapter canónico para ACES con mapeo explícito a AL, cycloplegic SER, K/corneal y provenance mínima.
2. Preparar un paquete de outreach / data-use request para ACES.
3. Mantener `Generation R` como segunda vía de colaboración para natural-history europeo y sidecars multimodales.
4. Mantener MASS España como conversación de colaboración para benchmarking de tratamiento.
5. Re-verificar si existe una liberación realmente pública del DIMS 36-month raw dataset antes de invertir en un adapter completo.
