# 🌀 Hallucin8: Surreal Memory Engine

**Hallucin8** is an automated surrealist art generator that crafts "fake memories." It pairs dreamlike micro-narratives with AI-generated visuals through a unique **Reciprocal Influence Loop** . Unlike standard generators, the story doesn't just describe the image—the image changes the direction of the story.

---

## ✨ Key Features

- **The Feedback Loop:** Text prompts generate an image; the image's visual features (colors, objects, "vibe") are analyzed to influence the next segment of the narrative.
- **Uncanny Cohesion:** Matches the unsettling nature of the prose with the visual artifacts of the AI art.
- **Micro-Narratives:** Optimized for short, punchy, and weirdly compelling storytelling.

---

## 🛠 Tech Stack

| **Component**         | **Technology**                        |
| --------------------- | ------------------------------------- |
| **LLM (Text)**        | GPT-4o / Claude 3.5 Sonnet            |
| **Diffusion (Image)** | Midjourney API / Stable Diffusion XL  |
| **Vision (Analysis)** | GPT-4o-vision (for the feedback loop) |
| **Orchestration**     | Python / LangChain                    |

---

## 🚀 How It Works

### 1. Initial Seed

A "Memory Seed" (a single word or abstract concept) is fed into the engine.

### 2. The Reciprocal Loop

**Python**

```
# Narrative to Image
prompt = f"A surreal memory about {seed}. Style: Ethereal, unsettling."
image_url = image_gen.generate(prompt)

# Image to Narrative (The Feedback)
visual_analysis = vision_model.analyze(image_url)
new_story_beat = llm.continue_story(visual_analysis)
```

### 3. Output

The final result is a "Memory Card"—a cohesive blend of a dreamlike image and a narrative that feels like it was plucked from someone else's subconscious.

---

## 📥 Installation

**Bash**

```
git clone https://github.com/yourusername/hallucin8.git
cd hallucin8
pip install -r requirements.txt
```

### Basic Usage

**Python**

```
from hallucin8 import MemoryGenerator

engine = MemoryGenerator(api_key="your_key")
memory = engine.create_memory(seed="a clock made of water")

print(memory.story)
memory.display()
```

---

## 🧪 Example Output

> **The Memory:** "I remember the library where the books were made of skin. When I opened the atlas, the maps began to sweat. I looked up, and the librarian had no face, only a single glowing moth where a mouth should be."

---

## 🗺 Roadmap

- [ ] **Emotional Weighting:** Set the "unsettling" meter from 'Whimsical' to 'Nightmarish'.
- [ ] **Audio Synthesis:** Generate ambient soundscapes for each memory.
- [ ] **Export to Physical:** Automated formatting for printing "Memory Polaroids."
