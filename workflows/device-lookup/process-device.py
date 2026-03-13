#!/usr/bin/env python3
"""
Device Image Workflow - Process device photos and create project documentation
"""

import os
import sys
import json
import re
from pathlib import Path
from datetime import datetime

WORKSPACE = Path("/home/ovn/.openclaw/workspace")
PROJECTS_DIR = WORKSPACE / "projects"

def slugify(text):
    """Convert text to URL-safe slug"""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text

def extract_device_info(image_path):
    """
    Extract device information from image.
    In production, use vision API or local model.
    """
    # Placeholder - user provides device name
    return None

def create_device_project(device_name, image_path=None):
    """Create project folder structure for device"""
    slug = slugify(device_name)
    project_dir = PROJECTS_DIR / slug
    
    if project_dir.exists():
        print(f"Project already exists: {project_dir}")
        return project_dir
    
    # Create directories
    (project_dir / "images").mkdir(parents=True)
    (project_dir / "svg").mkdir(parents=True)
    (project_dir / "manuals").mkdir(parents=True)
    (project_dir / "notes").mkdir(parents=True)
    
    # Copy image if provided
    if image_path and os.path.exists(image_path):
        import shutil
        shutil.copy(image_path, project_dir / "images" / "device.jpg")
    
    # Create README
    readme = f"""# {device_name}

## Status
In Progress - Needs analysis

## Discovered
{datetime.now().strftime('%Y-%m-%d')}

## Description
_Add description from image analysis_

## Specs
_Research and add specifications_

## Issues
_Document problems_

## Tasks
- [ ] Analyze image
- [ ] Find manual
- [ ] Research specifications
- [ ] Create SVG blueprint
- [ ] Document repair notes

## Files
- `images/` - Device photos
- `svg/` - Generated blueprints
- `manuals/` - Service documents
- `notes/` - Research notes
"""
    
    (project_dir / "README.md").write_text(readme)
    
    # Create workflow note
    notes = f"""# {device_name} - Notes

## Image Analysis
_Results from image analysis_

## Web Research
_Notes from web search_

## Specifications
_Collected specs_

## References
- Links to manuals
- Schematics
- Forum posts
"""
    (project_dir / "notes" / "research.md").write_text(notes)
    
    print(f"Created project: {project_dir}")
    return project_dir

def generate_svg_blueprint(device_name, device_type="EQUIPMENT"):
    """Generate a high-utility technical schematic with dynamic component data"""
    slug = slugify(device_name)
    project_dir = PROJECTS_DIR / slug
    svg_dir = project_dir / "svg"
    date_str = datetime.now().strftime('%Y.%m.%d')
    
    # Load dynamic component data if it exists
    data_path = project_dir / "blueprint_data.json"
    components = []
    if data_path.exists():
        try:
            with open(data_path, 'r') as f:
                data = json.load(f)
                components = data.get("components", [])
                device_type = data.get("type", device_type)
        except Exception as e:
            print(f"Error loading blueprint data: {e}")

    # Read technical specs from README
    readme_path = project_dir / "README.md"
    specs = []
    if readme_path.exists():
        content = readme_path.read_text()
        spec_match = re.search(r"## Specs\n(.*?)(?:\n##|$)", content, re.DOTALL)
        if spec_match:
            specs = [s.strip("- ") for s in spec_match.group(1).strip().split('\n')]

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 700">
  <defs>
    <pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">
      <path d="M 50 0 L 0 0 0 50" fill="none" stroke="#222" stroke-width="1"/>
    </pattern>
    <pattern id="smallGrid" width="10" height="10" patternUnits="userSpaceOnUse">
      <path d="M 10 0 L 0 0 0 10" fill="none" stroke="#222" stroke-width="0.5"/>
    </pattern>
  </defs>

  <rect width="1000" height="700" fill="#000" />
  <rect width="1000" height="700" fill="url(#smallGrid)" />
  <rect width="1000" height="700" fill="url(#grid)" />
  <rect x="20" y="20" width="960" height="660" fill="none" stroke="#00ffff" stroke-width="2" />
  
  <g transform="translate(680, 580)">
    <rect width="300" height="100" fill="#000" stroke="#00ffff" stroke-width="1" />
    <line x1="0" y1="50" x2="300" y2="50" stroke="#00ffff" stroke-width="1" />
    <line x1="150" y1="50" x2="150" y2="100" stroke="#00ffff" stroke-width="1" />
    <text x="10" y="30" fill="#00ffff" font-family="monospace" font-size="14" font-weight="bold">DEVICE: {device_name.upper()}</text>
    <text x="10" y="65" fill="#00ffff" font-family="monospace" font-size="10">DRAWING NO: {slug.upper()}-B01</text>
    <text x="10" y="85" fill="#00ffff" font-family="monospace" font-size="10">DATE: {date_str}</text>
    <text x="160" y="65" fill="#00ffff" font-family="monospace" font-size="10">SCALE: 1:1</text>
    <text x="160" y="85" fill="#00ffff" font-family="monospace" font-size="10">AGENT: JULES_v2.1</text>
  </g>

  <g transform="translate(680, 40)">
    <rect width="280" height="{40 + (len(specs) * 20)}" fill="#000" stroke="#00ffff" stroke-width="1" fill-opacity="0.8" />
    <text x="10" y="25" fill="#ffffff" font-family="monospace" font-size="12" font-weight="bold">TECHNICAL SPECIFICATIONS</text>
    <line x1="0" y1="35" x2="280" y2="35" stroke="#00ffff" stroke-width="1" />
    { "".join([f'<text x="10" y="{60 + i*20}" fill="#00ffff" font-family="monospace" font-size="10">• {s}</text>' for i, s in enumerate(specs)]) }
  </g>

  <!-- Main Schematic Visualization -->
  <g transform="translate(50, 50)" stroke="#00ffff" stroke-width="1" fill="none">
    <rect x="20" y="150" width="600" height="300" stroke-width="2" />
    
    <!-- Dynamic Component Rendering -->
    '''
    
    # If no dynamic components, render a placeholder layout
    if not components:
        svg += '''
    <rect x="50" y="180" width="150" height="80" stroke="#ffffff" />
    <text x="55" y="195" fill="#ffffff" font-family="monospace" font-size="8">[01] DISPLAY_UNIT</text>
    <circle cx="350" cy="250" r="40" stroke="#ffffff" />
    <text x="330" y="200" fill="#ffffff" font-family="monospace" font-size="8">[02] MAIN_V_CTRL</text>
        '''
    else:
        for i, comp in enumerate(components):
            label = comp.get("label", f"COMP_{i}")
            x, y = comp.get("x", 50), comp.get("y", 180)
            w, h = comp.get("w", 50), comp.get("h", 50)
            c_type = comp.get("type", "box")
            color = comp.get("color", "#ffffff")
            
            if c_type == "knob":
                svg += f'<circle cx="{x}" cy="{y}" r="{w/2}" stroke="{color}" />'
                svg += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-w/2}" stroke="{color}" stroke-width="0.5" />'
            elif c_type == "display":
                svg += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke="{color}" />'
                svg += f'<path d="M {x+5},{y+h-10} L {x+w-5},{y+h-10}" stroke="{color}" stroke-width="0.5" />'
            else: # box/switch
                svg += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke="{color}" />'
            
            svg += f'<text x="{x}" y="{y-5}" fill="{color}" font-family="monospace" font-size="7">[{i:02d}] {label}</text>'

    svg += '''
  </g>

  <!-- Component Legend -->
  <g transform="translate(40, 520)">
    <rect width="400" height="140" fill="#000" stroke="#00ffff" stroke-width="1" />
    <text x="10" y="25" fill="#ffffff" font-family="monospace" font-size="12" font-weight="bold">COMPONENT LEGEND</text>
    <line x1="0" y1="35" x2="400" y2="35" stroke="#00ffff" stroke-width="1" />
    '''
    
    if not components:
        svg += '<text x="10" y="60" fill="#ffffff" font-family="monospace" font-size="10">[01] PRIMARY ANALOG DISPLAY</text>'
    else:
        for i, comp in enumerate(components[:5]): # Show first 5 in legend
            svg += f'<text x="10" y="{60 + i*20}" fill="#ffffff" font-family="monospace" font-size="10">[{i:02d}] {comp.get("description", comp.get("label"))}</text>'

    svg += '''
  </g>
</svg>'''
    
    svg_path = svg_dir / f"{slug}-blueprint.svg"
    svg_path.write_text(svg)
    print(f"Generated Data-Injected Technical Blueprint: {svg_path}")
    return svg_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: process-device.py <device-name> [image-path]")
        sys.exit(1)
    
    device_name = sys.argv[1]
    image_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    project = create_device_project(device_name, image_path)
    generate_svg_blueprint(device_name)
    
    print(f"\nProject ready: {project}")
