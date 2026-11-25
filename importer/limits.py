"""Limits the importer enforces on incoming customer files."""

# Largest CSV row, in bytes, the importer accepts.
MAX_ROW_BYTES = 16384

# Largest customer file, in bytes, the importer opens.
MAX_FILE_BYTES = 50 * 1024 * 1024

# Columns every customer file must have.
REQUIRED_COLUMNS = ("customer_id", "name", "email", "country")

# Countries the reports database holds customers of.
SUPPORTED_COUNTRIES = ("DE", "FR", "NL", "PL", "CZ")
