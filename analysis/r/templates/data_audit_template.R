# Copy this file into a working script when you need a dataset-specific audit.

source("analysis/r/data_audit.R")

custom_key_columns <- c("record_id")

# Replace the path below with a real data file or a working copy.
result <- audit_data("analysis/data/public_dry_run_sample.csv", key_columns = custom_key_columns)
write_audit_outputs(result)

