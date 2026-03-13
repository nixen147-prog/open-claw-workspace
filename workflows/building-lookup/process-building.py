#!/usr/bin/env python3
import os
import sys
import json
import re
from pathlib import Path
from datetime import datetime

WORKSPACE = Path("/home/ovn/.openclaw/workspace")
PROJECTS_DIR = WORKSPACE / "projects"

def slugify(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')

def create_building_project(name):
    slug = slugify(name)
    project_dir = PROJECTS_DIR / slug
    (project_dir / "svg").mkdir(parents=True, exist_ok=True)
    (project_dir / "view").mkdir(parents=True, exist_ok=True)
    return project_dir

def generate_building_svg(project_dir):
    data = json.loads((project_dir / "building_data.json").read_text())
    name = data["name"]
    structures = data.get("structures", [])
    slug = slugify(name)
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1200">
  <defs>
    <pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">
      <path d="M 50 0 L 0 0 0 50" fill="none" stroke="#222" stroke-width="1"/>
    </pattern>
  </defs>

  <rect width="1000" height="1200" fill="#000" />
  <rect width="1000" height="1200" fill="url(#grid)" />
  <rect x="20" y="20" width="960" height="1160" fill="none" stroke="#00ffff" stroke-width="2" />
  
  <text x="500" y="60" fill="#00ffff" font-family="monospace" font-size="28" text-anchor="middle" font-weight="bold">SITE ANALYSIS: {name.upper()}</text>
  
  <!-- Section A: Site Map (Top Down) -->
  <g transform="translate(100, 100)">
    <text x="0" y="-10" fill="#ffffff" font-family="monospace" font-size="14">A. SITE FOOTPRINT (4,605 m²)</text>
    <rect width="800" height="400" fill="none" stroke="#00ffff" stroke-dasharray="5,5" />
    '''
    
    for i, s in enumerate(structures):
        px, py = s.get("pos_x", 50), s.get("pos_y", 50)
        sw, sd = s.get("width", 20), s.get("depth", 20)
        svg += f'''
    <rect x="{px}" y="{py}" width="{sw}" height="{sd}" fill="#00ffff" fill-opacity="0.2" stroke="#00ffff" stroke-width="1.5" />
    <text x="{px}" y="{py-5}" fill="#00ffff" font-family="monospace" font-size="10">[{i+1}] {s['label']}</text>
    '''

    svg += f'''
  </g>

  <!-- Section B: Technical Elevation (Main Structure) -->
  <g transform="translate(100, 950) scale(1, -1)">
    <text x="0" y="10" transform="scale(1, -1)" fill="#ffffff" font-family="monospace" font-size="14">B. ELEVATION (MAIN UNIT)</text>
    <rect x="0" y="0" width="800" height="2" fill="#00ffff" />
    '''
    
    if structures:
        main = structures[0]
        levels = main.get("levels", 1)
        h = main.get("level_height", 3)
        total_h = levels * h
        svg += f'<rect x="250" y="2" width="300" height="{total_h * 5}" fill="none" stroke="#00ffff" stroke-width="2" />'
        for i in range(1, levels + 1):
            svg += f'<line x1="250" y1="{i * h * 5}" x2="550" y2="{i * h * 5}" stroke="#00ffff" stroke-width="0.5" stroke-opacity="0.5" />'

    svg += f'''
  </g>
  
  <!-- Footer Metadata -->
  <g transform="translate(650, 1080)">
    <rect width="300" height="80" fill="#00ffff" fill-opacity="0.05" stroke="#00ffff" />
    <text x="10" y="25" fill="#00ffff" font-family="monospace" font-size="12">AGENT: JULES_v2.6</text>
    <text x="10" y="45" fill="#00ffff" font-family="monospace" font-size="12">ENGINE: SITE_DECIPHER</text>
    <text x="10" y="65" fill="#00ffff" font-family="monospace" font-size="12">TOTAL BUILDINGS: {len(structures)}</text>
  </g>
</svg>'''
    
    (project_dir / "svg" / f"{slug}-site-plan.svg").write_text(svg)

def generate_3d_html(project_dir):
    data = json.loads((project_dir / "building_data.json").read_text())
    name = data["name"]
    structures = data.get("structures", [])
    
    html = f'''<!DOCTYPE html>
<html>
<head>
    <title>Jules Site 3D: {name}</title>
    <style>
        body {{ margin: 0; background: #000; color: #00ffff; font-family: monospace; overflow: hidden; }}
        #ui {{ position: absolute; top: 20px; left: 20px; width: 300px; background: rgba(0,255,255,0.1); border: 1px solid #00ffff; padding: 15px; pointer-events: none; }}
        #ui h1 {{ font-size: 18px; margin-top: 0; }}
        .stat {{ font-size: 12px; margin-bottom: 5px; }}
        canvas {{ display: block; }}
    </style>
</head>
<body>
    <div id="ui">
        <h1>{name.upper()}</h1>
        <div class="stat">TOTAL BUILDINGS: {len(structures)}</div>
        <div class="stat">SITE AREA: 4,605 m²</div>
        <hr style="border-color: #00ffff">
        '''
    for i, s in enumerate(structures):
        html += f'<div class="stat">[{i+1}] {s["label"]} ({s["year"]})</div>'
    
    html += f'''
        <p style="font-size: 10px; margin-top: 20px;">[3D ACTIVE: Gemini/Jules Engine]</p>
    </div>
    <script type="importmap">
    {{
        "imports": {{
            "three": "https://unpkg.com/three@0.160.0/build/three.module.js",
            "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/"
        }}
    }}
    </script>
    <script type="module">
        import * as THREE from 'three';
        import {{ OrbitControls }} from 'three/addons/controls/OrbitControls.js';

        const scene = new THREE.Scene();
        const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 2000);
        const renderer = new THREE.WebGLRenderer({{ antialias: true }});
        renderer.setSize(window.innerWidth, window.innerHeight);
        document.body.appendChild(renderer.domElement);

        const controls = new OrbitControls(camera, renderer.domElement);
        const gridHelper = new THREE.GridHelper(500, 50, 0x00ffff, 0x111111);
        scene.add(gridHelper);

        const structures = {json.dumps(structures)};
        
        structures.forEach((s, i) => {{
            const totalH = s.levels * s.level_height;
            const geometry = new THREE.BoxGeometry(s.width, totalH, s.depth);
            const material = new THREE.MeshBasicMaterial({{ 
                color: 0x00ffff, 
                wireframe: true, 
                transparent: true, 
                opacity: 0.6 
            }});
            const mesh = new THREE.Mesh(geometry, material);
            
            // Adjust coordinates to fit our scene scale
            mesh.position.set(s.pos_x - 250, totalH/2, s.pos_y - 200);
            scene.add(mesh);

            // Add inner solid floor blocks
            const solidGeo = new THREE.BoxGeometry(s.width, totalH, s.depth);
            const solidMat = new THREE.MeshBasicMaterial({{ color: 0x00ffff, transparent: true, opacity: 0.05 }});
            const solidMesh = new THREE.Mesh(solidGeo, solidMat);
            solidMesh.position.copy(mesh.position);
            scene.add(solidMesh);
        }});

        camera.position.set(200, 150, 200);
        controls.update();

        function animate() {{
            requestAnimationFrame(animate);
            controls.update();
            renderer.render(scene, camera);
        }}
        animate();

        window.addEventListener('resize', () => {{
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        }});
    </script>
</body>
</html>'''
    
    (project_dir / "view" / "index.html").write_text(html)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: process-building.py <name>")
        sys.exit(1)
    
    name = sys.argv[1]
    project = create_building_project(name)
    generate_building_svg(project)
    generate_3d_html(project)
    print(f"Site Project Completed: {project}")
