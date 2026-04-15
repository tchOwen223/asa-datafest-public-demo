# Copy this file into a working script when you need dataset-specific QA rules.

source("analysis/r/qa_checks.R")

custom_rules <- list(
  required_columns = c("record_id", "market", "quarter"),
  key_columns = c("record_id"),
  numeric_ranges = list(
    sqft = c(0, Inf),
    rent_psf = c(0, Inf)
  ),
  allowed_values = list(
    deal_type = c("lease", "renewal", "sale")
  )
)

result <- run_qa("analysis/data/public_dry_run_sample.csv", custom_rules)
dir.create("analysis/outputs/qa", recursive = TRUE, showWarnings = FALSE)
write.csv(result$issues, "analysis/outputs/qa/qa_issues.csv", row.names = FALSE)

