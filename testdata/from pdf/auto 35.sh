find . -type d -print0 | while IFS= read -r -d '' dir; do
    output="$dir/result_3_5_lite.json"

    # Skip directories where the result JSON already exists.
    if [ -f "$output" ]; then
        echo "Skipping $dir (result already exists)"
        continue
    fi

    # Find hidden JPG images in this directory.
    mapfile -d '' images < <(
        find "$dir" -maxdepth 1 -type f -name '.*.jpg' -print0
    )

    # Skip directories without matching images.
    if [ "${#images[@]}" -eq 0 ]; then
        continue
    fi

    echo "Processing directory: $dir"
    echo "Found ${#images[@]} images"

    # Build curl arguments.
    curl_args=()
    for image in "${images[@]}"; do
        curl_args+=(-F "files=@${image}")
    done

    # Send request and save the response.
    if curl -sS -f -X POST "http://localhost:8000/extract" \
        "${curl_args[@]}" \
        -o "$output"; then
        echo "Saved: $output"
    else
        echo "ERROR: Request failed for $dir" >&2
        rm -f "$output"
    fi
done
