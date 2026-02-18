# Suggested Enhancements for Teacher Configuration Schema

Based on the goal of creating a "Vocational AI structure," here are fields I recommend adding to the basic list (Title, Steps, Description, Tools, Success Criteria).

## 1. Safety & Compliance (Critical for Vocational)
- **`safety_warnings` (Global)**: High-level warnings for the entire job (e.g., "Wear safety glasses," "High Voltage").
- **`safety_critical` (Per Step)**: Boolean flag. If `true`, the UI should require an explicit "I acknowledge" or a strict verification before proceeding.
- **`ppe_required`**: List of Personal Protective Equipment needed (Gloves, Goggles, Ear protection).

## 2. Educational Context
- **`difficulty`**: (Beginner, Intermediate, Advanced). Helps students know what they are getting into.
- **`estimated_duration_minutes`**: Helps in planning the lesson.
- **`common_mistakes` (Per Step)**: Extremely valuable for learners. Example: "Don't overtighten this bolt, you will crack the ceramic."
- **`prerequisites`**: Skills or previous lessons required.

## 3. AI & Visual Guidance
- **`visual_cues`**: Text description of what to look for in the frame (e.g., "The rusty bolt," "The blue wire"). This can help the vision model later if we want to add bounding boxes.
- **`voiceover_script`**: If we generated a text-to-speech audio track, this would be the specific script for the AI instructor to speak, optimized for clarity vs. just the raw description.

## 4. Tools & Resources
- **`tools_required` (Structured)**: Instead of just a string list, use objects with:
    - `name`
    - `type` (Hand tool, Power tool, Diagnostic)
    - `spec` (e.g., "10mm socket" vs just "Socket")

## 5. Verification
- **`verification_method`**: How is success verified?
    - `visual_check`: AI can see it (e.g., "Wire is connected").
    - `measurement`: Student must input a value (e.g., "Multimeter reads 24V").
    - `manual_confirm`: Student simple clicks "Done".
