# Report-ready data contract

The tutorial consumes prepared HealthFerm observations and existing classes. It does not process reads, assign taxonomy, infer classes or compute indicator taxa. Bundled values are original prepared data, not synthetic records.

## Required files

`../input_files.json` maps these roles to filenames; edit that manifest for your own exports.

| Key | Bundled filename | Purpose |
| --- | --- | --- |
| `metadata` | `sd_metadata.xlsx` | Practice variables, flour grouping and coordinates. |
| `language_metadata` | `20250331_all_samples_with_language_sourdough_name_flour_nans_replaced.xlsx` | Report names and language/hub selection. Lab/age values are taken from primary metadata. |
| `distance_features` | `20250306_combined_features_ITS_16S_reports_all_sourdoughs.csv` | Combined features for Bray–Curtis; sample IDs in the first column. |
| `annotated_features` | `20250306_combined_features_ITS_16S_reports_with_provenance_and_species_annotation.csv` | Taxon features ending in ` (16S)` or ` (ITS)`; IDs in the first column. |
| `clusters` | `20250424_dada_cleaned6_with_5_clusters.csv` | IDs in the first column, integer `cluster` (1–5); other columns ignored. |
| `positive_indicators` | `positive_indicator_taxa_by_cluster.json` | Supplied taxa enriched in each class. |
| `negative_indicators` | `negative_indicator_taxa_by_cluster.json` | Supplied taxa depleted in each class. |

The two feature tables must have identical sample sets. Every feature sample requires one row in both metadata workbooks and a class assignment. Extra metadata/class rows are excluded before cohort statistics. IDs are stripped of surrounding whitespace; blank/duplicate keys are rejected. Export IDs as text: leading zeroes cannot be recovered once lost in Excel.

Stored distance-feature rows must sum to **1**. Their existing feature weights are preserved for Bray–Curtis. The bundled annotated table also sums to 1, but its bacterial and yeast totals vary between samples. On loading, the tutorial normalizes each annotated marker block separately to 1 for composition and 5% thresholds. Those combined marker totals are not estimates of absolute bacterial/yeast abundance. Do not infer between-marker cell ratios from these tables.

Both marker blocks must have a positive total in every sample; numeric abundance values must be finite and nonnegative. Taxon names require the marker suffixes, including when the same name appears in both markers. For new data, document your upstream marker weighting for distances and class inference. To give equally weighted marker profiles, normalize each separately, concatenate, then divide each combined row by its total. Do not change weighting for an existing class analysis without reconsidering class assignments.

The five-class template requires at least one sample in each class 1–5. Each sample has one class shared across its bacterial and yeast panels. Classes are supplied study-specific results, not universal microbiome types.

## Metadata fields and units

Both workbooks require unique `sample_id` and `p_name_sourdough`. A blank selected name becomes “sourdough”. Additional source columns are unused unless listed here.

| Workbook | Required field | Meaning / units |
| --- | --- | --- |
| `metadata` | `latitude`, `longitude` | Decimal degrees (WGS84); missing/invalid locations are omitted from the location plot. |
| `metadata` | `r_flour_type` | Grouping variable for the same-flour median. |
| `language_metadata` | `r_flour_type_lang` | Translated flour label retained for compatibility with translated workflows. |
| `language_metadata` | `language`, `hub` | Language name (e.g. `English`) and site/delivery group. |
| `metadata` | `pH_laboratory` | Measured pH, numeric or empty. |
| `metadata` | `cfu_lab`, `cfu_yeasts` | **log10(CFU/g)**, not raw cell counts or sequencing proportions. |
| `metadata` | `dough_age` | Age in years. |
| `metadata` | `r_temp_feeding`, `r_temp_storage` | °C. |
| `metadata` | `r_time_feeding` | Hours. |
| `metadata` | `dough_yield` | Dimensionless; preserve/document your study's convention. |
| `metadata` | `r_dough_size_feeding` | Grams. |
| `metadata` | `r_backslop_freq` | Backslops per month. |
| `metadata` | `r_ph_value_citizen`, `r_bread_ph` | Home-measured sourdough/bread pH. |
| `metadata` | `bread_density` | g/cm³. |

Missing numeric values use empty cells, not strings like `unknown`. No cohort-mean imputation occurs. Missing personal lab values read “not measured”; histograms omit missing values. Missing practice axes are omitted; fewer than three produce an explanatory panel. The primary `metadata` supplies all numeric measurements. The historical language workbook already contains mean-filled lab values; the loader replaces its lab/age fields with the primary values after sample alignment, preserving original missing measurements. Language/name metadata supply names and grouping labels, not authoritative lab values.

Example adapter fragment for data that start with **raw** CFU/g:

```python
import numpy as np

# Define zero/below-detection handling for your study before exporting.
metadata["cfu_lab"] = np.log10(raw_bacterial_cfu_per_g.where(raw_bacterial_cfu_per_g > 0))
metadata["sample_id"] = metadata["sample_id"].astype("string").str.strip()
metadata.to_excel("my_metadata.xlsx", index=False)
```

Do not apply that log transform to the bundled data: they are already on the log10 scale. This illustrates a conversion, not a full upstream pipeline.

## Indicator JSON format

```json
{
  "16S": {
    "multiple": {"Cluster 1": ["Bacterial taxon A"]},
    "unique": {"Cluster 1": ["Bacterial taxon B"]}
  },
  "ITS": {
    "multiple": {"Cluster 1": ["Yeast taxon A"]},
    "unique": {"Cluster 1": []}
  }
}
```

Provide actual entries for classes 1–5. Missing class entries are treated as empty lists. `multiple` means the taxon indicates several classes; `unique` means one. Both positive and negative files use this structure. The current English template uses positive bacterial indicator text; other lists remain available for adaptation.

## Supplementary historical inputs

The four files `20250306_16S_relative_abundance.csv`, `20250306_ITS_relative_abundance.csv`, `20250306_16S_relative_abundance_table_for_report_generation.csv` and `20250306_ITS_relative_abundance_table_for_report_generation.csv` are retained marker-level production inputs. The portable tutorial does not read them. Each uses sample IDs in its first column and taxa in other columns. Never assume their row orders match.

The [original production workflows](../../sourdough-production-notebooks/README.md) additionally reference external QIIME artifacts, taxonomy mapping pickles and intermediates.
