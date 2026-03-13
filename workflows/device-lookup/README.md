# Device Image Workflow

## Trigger
User sends/shares an image of a device via Telegram

## Workflow Steps

### 1. Analyze Image
- Identify the device from the image
- Extract model numbers, brand, type
- Note visible ports, controls, labels

### 2. Web Research
- Search for device specifications
- Find service manuals, user guides
- Locate schematics and repair resources

### 3. Create Project Structure
```
~/.openclaw/workspace/projects/[device-name]/
├── README.md          # Device info, specs, status
├── images/           # User-provided images
├── svg/              # Generated blueprints
├── manuals/          # Downloaded PDFs
└── notes/            # Repair notes
```

### 4. Generate SVG Blueprint
- Create neon-style line art
- Or create technical schematic SVG
- Based on research and image analysis

### 5. Update Workspace
- Add to TOOLS.md
- Create memory entry

## Usage
When user shares device image, execute this workflow automatically.

## Requirements
- Image analysis capability
- Web search access
- SVG generation tools
