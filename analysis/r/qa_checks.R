# QA starter for DataFest
# Base R only and intentionally conservative.

is_blank <- function(x) {
  is.na(x) | trimws(as.character(x)) == ""
}

safe_read_csv <- function(path) {
  read.csv(
    path,
    stringsAsFactors = FALSE,
    na.strings = c("", "NA", "N/A"),
    check.names = FALSE
  )
}

check_required_columns <- function(df, required_columns) {
  missing <- setdiff(required_columns, names(df))
  if (length(missing) == 0) {
    return(data.frame())
  }

  data.frame(
    rule = "required_columns",
    column = missing,
    issue = "missing required column",
    stringsAsFactors = FALSE
  )
}

check_duplicate_keys <- function(df, key_columns) {
  if (length(key_columns) == 0) {
    return(data.frame())
  }

  missing_keys <- setdiff(key_columns, names(df))
  if (length(missing_keys) > 0) {
    stop(paste("Missing key columns:", paste(missing_keys, collapse = ", ")))
  }

  dup_index <- duplicated(df[key_columns]) | duplicated(df[key_columns], fromLast = TRUE)
  if (!any(dup_index)) {
    return(data.frame())
  }

  data.frame(
    rule = "duplicate_keys",
    row_number = which(dup_index),
    issue = "duplicate key combination",
    stringsAsFactors = FALSE
  )
}

check_numeric_range <- function(df, column, min_value = -Inf, max_value = Inf) {
  if (!column %in% names(df)) {
    return(data.frame(
      rule = "numeric_range",
      column = column,
      issue = "missing numeric column",
      stringsAsFactors = FALSE
    ))
  }

  values <- suppressWarnings(as.numeric(df[[column]]))
  bad <- which(!is_blank(df[[column]]) & (is.na(values) | values < min_value | values > max_value))

  if (length(bad) == 0) {
    return(data.frame())
  }

  data.frame(
    rule = "numeric_range",
    column = column,
    row_number = bad,
    issue = paste("outside range", min_value, "to", max_value),
    stringsAsFactors = FALSE
  )
}

check_allowed_values <- function(df, column, allowed_values) {
  if (!column %in% names(df)) {
    return(data.frame(
      rule = "allowed_values",
      column = column,
      issue = "missing categorical column",
      stringsAsFactors = FALSE
    ))
  }

  bad <- which(!is_blank(df[[column]]) & !(df[[column]] %in% allowed_values))
  if (length(bad) == 0) {
    return(data.frame())
  }

  data.frame(
    rule = "allowed_values",
    column = column,
    row_number = bad,
    issue = "value not in allowed set",
    stringsAsFactors = FALSE
  )
}

run_qa <- function(path, rules) {
  df <- safe_read_csv(path)

  issues <- list(
    check_required_columns(df, rules$required_columns),
    check_duplicate_keys(df, rules$key_columns)
  )

  if (length(rules$numeric_ranges) > 0) {
    for (column in names(rules$numeric_ranges)) {
      range <- rules$numeric_ranges[[column]]
      issues[[length(issues) + 1]] <- check_numeric_range(df, column, range[1], range[2])
    }
  }

  if (length(rules$allowed_values) > 0) {
    for (column in names(rules$allowed_values)) {
      issues[[length(issues) + 1]] <- check_allowed_values(df, column, rules$allowed_values[[column]])
    }
  }

  issue_columns <- unique(unlist(lapply(issues, names)))
  if (length(issue_columns) == 0) {
    issues <- data.frame()
  } else {
    align_issue <- function(x) {
      if (is.null(x) || nrow(x) == 0) {
        return(NULL)
      }
      for (column in setdiff(issue_columns, names(x))) {
        x[[column]] <- NA
      }
      x[issue_columns]
    }

    issues <- do.call(rbind, Filter(Negate(is.null), lapply(issues, align_issue)))
    if (is.null(issues)) {
      issues <- data.frame()
    }
  }

  list(
    row_count = nrow(df),
    issue_count = nrow(issues),
    issues = issues
  )
}

default_rules <- list(
  required_columns = c("record_id", "market", "quarter", "deal_type", "sqft", "rent_psf"),
  key_columns = c("record_id"),
  numeric_ranges = list(
    sqft = c(0, Inf),
    rent_psf = c(0, Inf),
    vacancy_rate = c(0, 1)
  ),
  allowed_values = list(
    deal_type = c("lease", "renewal", "sale")
  )
)

main <- function() {
  args <- commandArgs(trailingOnly = TRUE)
  if (length(args) < 1) {
    stop("Usage: Rscript analysis/r/qa_checks.R <input_csv>")
  }

  result <- run_qa(args[1], default_rules)
  output_dir <- "analysis/outputs/qa"
  dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)
  write.csv(result$issues, file.path(output_dir, "qa_issues.csv"), row.names = FALSE)

  cat("Rows:", result$row_count, "\n")
  cat("Issues:", result$issue_count, "\n")
  cat("QA outputs written to analysis/outputs/qa\n")
}

if (sys.nframe() == 0) {
  main()
}
