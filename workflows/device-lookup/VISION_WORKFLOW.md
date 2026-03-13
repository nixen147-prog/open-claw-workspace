# Vision-to-Blueprint (v3.0) Workflow

## Goal
To autonomously convert a single physical photograph of a hardware device into a dimensionally accurate technical schematic by leveraging multimodal LLM vision to identify and spatialize front-panel components without manual coordinate entry.

## Execution Steps

### 1. Visual Analysis (`VISION_SCAN`)
- **Input:** Image file from `media/inbound/`.
- **Method:** Jules (Gemini 1.5 Pro) scans the image to identify component types and their relative positions.
- **Accuracy Target:** 90% spatial alignment with the physical unit.

### 2. Data Synthesis (`DATA_CONVERSION`)
- **Action:** Generate or update `blueprint_data.json` in the project folder.
- **Schema:**
  ```json
  {
    "type": "DEVICE_TYPE",
    "components": [
      { "label": "NAME", "x": 0, "y": 0, "w": 0, "h": 0, "type": "knob/display/box", "description": "INFO" }
    ]
  }
  ```

### 3. Technical Drafting (`SVG_RENDER`)
- **Action:** Run `process-device.py` to convert JSON data into a high-utility CAD-style SVG.

### 4. Project Integration (`DOCUMENTATION`)
- **Action:** Update `README.md` and `notes/research.md` with the newly discovered layout details and potential fault areas.

---
**Status:** IMPLEMENTING v3.0 | **Agent:** JULES
