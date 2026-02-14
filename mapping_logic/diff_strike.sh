#!/bin/bash
# shadow_vault/pdf_diff/mapping_logic/diff_strike.sh

HS_DIR="/Users/claw/Downloads/Original Reports/HubSpot"
SF_DIR="/Users/claw/Downloads/Original Reports/SalesForce"

# Open Diffchecker with two files
diff_files() {
    local hs_file="$1"
    local sf_file="$2"
    echo "🔱 Initiating comparison: $hs_file vs $sf_file"
    diffchecker "$HS_DIR/$hs_file" "$SF_DIR/$sf_file"
}

# Add logic here to iterate through the ledger
# To be called via Thoth for specific batches.
