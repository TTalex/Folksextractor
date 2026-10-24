output="../results_3_8.csv"
# Create the CSV header if the file doesn't exist
if [[ ! -f "$output" ]]; then
    echo '"EAN","Quantity","Unit of measure","Cluster Quantity","Packaging Type","Produce Type","Product Type","Attribute 1","Attribute 2","Brand","Product Category","Department","Status Anforderungen","Team","Origin","Quality Indication"' > "$csv_file"
fi

find . -type d -print0 | while IFS= read -r -d '' dir; do
    echo "Processing directory: $dir"

    if [[ ! -f "$dir/result.json" ]]; then
        echo "Skipping directory: $dir"
        continue
    fi

    # Extract the JSON fields and append a CSV row
    jq -r --arg ean "$dir" '.data |
    [
        $ean,
        (.quantity | tostring),
        .unit,
        (if .cluster_quantity == null then "" else (.cluster_quantity | tostring) end),
        .packaging_type,
        (if .is_organic then "Organic" else "Conventional" end),
        "Tomato",
        .variant,
        (if .flavor_other != null then .flavor_other else .flavor end),
        .brand,
        "Canned Tomatoes",
        "",
        "",
        "",
        "",
        ""
    ] | @csv
    ' "$dir/result.json" >> "$output"

done
