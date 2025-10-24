#!/bin/bash

# Detect Blender version
BLENDER_EXEC=${1:-blender}  # Use argument if provided, else default 'blender'

if ! command -v "$BLENDER_EXEC" &> /dev/null; then
    echo "Blender executable not found: $BLENDER_EXEC"
    exit 1
fi

# Get version numbers
VERSION=$("$BLENDER_EXEC" --version | head -n1 | awk '{print $2}')
MAJOR=$(echo "$VERSION" | cut -d. -f1)
MINOR=$(echo "$VERSION" | cut -d. -f2)

# Construct user scripts/addons path
ADDONS_PATH="$HOME/.config/blender/$MAJOR.$MINOR/scripts/addons"

echo "Detected Blender version: $VERSION"
echo "Blender user addons path: $ADDONS_PATH"

# Optional: create the folder if it doesn't exist
mkdir -p "$ADDONS_PATH"
echo "Folder ensured: $ADDONS_PATH"
ln -s "$(pwd)/BlenderScriptsExtension" "$ADDONS_PATH/BlenderScriptsExtension"
