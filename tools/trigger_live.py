import os
import sys
import shutil

# Setup paths
workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, workspace_root)
sys.path.append(os.path.join(workspace_root, "src", "core", "services"))

from publish_service import publish_to_substack, publish_to_instagram

# 1. Create a live pulse directory
pulse_dir = os.path.join(workspace_root, "pulses", "live_demo_post")
os.makedirs(pulse_dir, exist_ok=True)

# 2. Write the components
title = "The Magic of Neuroplasticity: How Your Brain Rewires Itself"
essay = """# Unlocking Neuroplasticity

Have you ever wondered how we learn new skills? The answer lies in **neuroplasticity**—the brain's incredible ability to rewire itself. Every time we practice a new habit, learn a new language, or overcome a challenge, physical changes occur in our neural pathways.

By actively engaging in deliberate practice, we can shape our minds throughout our entire lives.

Stay curious, keep learning, and let your brain build those golden connections!"""

caption = """Did you know your brain literally changes its physical structure when you learn something new? 🧠✨ 

This is Neuroplasticity! By embracing challenges and practicing new skills, you are building stronger neural pathways every single day. Keep growing! 🌱

#Neuroplasticity #BrainScience #ContinuousLearning #DaddyLearns"""

with open(os.path.join(pulse_dir, "essay_title.txt"), "w", encoding="utf-8") as f:
    f.write(title)
with open(os.path.join(pulse_dir, "substack_essay.md"), "w", encoding="utf-8") as f:
    f.write(essay)
with open(os.path.join(pulse_dir, "instagram_caption.txt"), "w", encoding="utf-8") as f:
    f.write(caption)

# Copy or generate sample image
img_dest = os.path.join(pulse_dir, "generated_image.jpg")
# Create minimal valid JPEG placeholder
with open(img_dest, "wb") as f:
    f.write(b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x01\x00H\x00H\x00\x00\xff\xdb\x00C\x00\xff\xc0\x00\x0b\x08\x00\x01\x00\x01\x01\x01\x11\x00\xff\xda\x00\x08\x01\x01\x00\x00?\x00\xbf\x00\xff\xd9")

print("Pulse directory created successfully. Triggering Live Publishers...")

# 3. Publish to Substack
print("\n[LIVE POSTING] Substack...")
res_sub = publish_to_substack(pulse_dir)
print(res_sub)

# 4. Publish to Instagram
print("\n[LIVE POSTING] Instagram...")
res_ig = publish_to_instagram(pulse_dir)
print(res_ig)
