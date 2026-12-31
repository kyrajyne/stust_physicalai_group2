# Data Verification — cutlery-sm-v2

- Dataset: https://huggingface.co/datasets/blingblongringrong/cutlery-sm-v2 (180 episodes = v1 + 65 far-knife, 260,100 frames, 60 fps)
- Specs: `my_specs/object_pose.ttl`, `my_specs/image_augmentation.ttl`, `my_specs/object_property.ttl`
- Result: **ALL 3 specs met (exit code 0, 0 violations)**
  - Fork position: 9/9 cells met (3 minor <4 mm drift warnings: eps 51, 110, 123)
  - Knife position: 9/9 cells met (far row `y=3.167–3.200 m`: `0, 0, 1` -> `16, 16, 19`; 69 eps beyond `y=3.155`)
  - Lighting (`rect_light`): 9/9 cells met (15–25 eps/cell, intensity `2559–7996`, temp `3002–6489 K`)
  - Color references: 96 name / 84 color; constant object colors
- Integrity: 0 missing episodes (`0..179`), 0 NaNs/Infs, all 1,445 frames (`24.08 s`)
- Rollout & `store.py compare` (both `act_cutlery_v1` and `act_cutlery_v2`): planned in lab Linux GPU environment
