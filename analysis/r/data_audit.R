# Data audit starter for DataFest
# Base R only so the team can run this without package setup.

safe_read_csv <- function(path) {
  read.csv(
    path,
    stringsAsFactors = FALSE,
    na.strings = c("", "NA", "N/A"),
    check.names = FALSE
  )
}

is_blank <- function(x) {
  is.na(x) | trimws(as.character(x)) == ""
}

profile_columns <- function(df) {
  data.frame(
    column = names(df),
    class = vapply(df, function(x) class(x)[1], character(1)),
    missing_count = vapply(df, function(x) sum(is_blank(x)), integer(1)),
    unique_count = vapply(df, function(x) length(unique(as.character(x[!is_blank(x)]))), integer(1)),
    stringsAsFactors = FALSE
  )
}

find_duplicates <- function(df, key_columns = character()) {
  if (length(key_columns) == 0) {
    return(data.frame())
  }

  missing_keys <- setdiff(key_columns, names(df))
  if (length(missing_keys) > 0) {
    stop(paste("Missing key columns:", paste(missing_keys, collapse = ", ")))
  }

  key_frame <- df[key_columns]
  dup_index <- duplicated(key_frame) | duplicated(key_frame, fromLast = TRUE)

  if (!any(dup_index)) {
    return(data.frame())
  }

  result <- df[dup_index, , drop = FALSE]
  result$row_number <- which(dup_index)
  result
}

audit_data <- function(path, key_columns = character()) {
  df <- safe_read_csv(path)

  list(
    input_path = normalizePath(path, winslash = "/", mustWork = FALSE),
    row_count = nrow(df),
    column_count = ncol(df),
    column_profile = profile_columns(df),
    duplicate_rows = find_duplicates(df, key_columns = key_columns),
    sample_rows = head(df, 5)
  )
}

write_audit_outputs <- function(result, output_dir = "analysis/outputs/audit") {
  dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

  write.csv(result$column_profile, file.path(output_dir, "column_profile.csv"), row.names = FALSE)
  write.csv(result$sample_rows, file.path(output_dir, "sample_rows.csv"), row.names = FALSE)

  if (nrow(result$duplicate_rows) > 0) {
    write.csv(result$duplicate_rows, file.path(output_dir, "duplicate_rows.csv"), row.names = FALSE)
  }
}

main <- function() {
  args <- commandArgs(trailingOnly = TRUE)
  if (length(args) < 1) {
    stop("Usage: Rscript analysis/r/data_audit.R <input_csv> [key_column_1,key_column_2,...]")
  }

  key_columns <- character()
  if (length(args) >= 2 && nzchar(args[2])) {
    key_columns <- strsplit(args[2], ",", fixed = TRUE)[[1]]
  }

  result <- audit_data(args[1], key_columns = key_columns)
  write_audit_outputs(result)

  cat("Rows:", result$row_count, "\n")
  cat("Columns:", result$column_count, "\n")
  cat("Audit outputs written to analysis/outputs/audit\n")
}

if (sys.nframe() == 0) {
  main()
}

