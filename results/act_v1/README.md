# ACT policy v1 (baseline)

- Model: https://huggingface.co/AnhChenYunMJ/act_cutlery_v1
- Dataset: https://huggingface.co/datasets/blingblongringrong/cutlery-sm-v1 (115 episodes)
- Training: 100,000 steps, batch size 8, chunk size 100, learning rate 1e-5, RTX 4090, 2 h 11 min
- Final training loss: 0.031
- Data check: lighting and object property specs met; object pose spec not met
  (the three farthest knife cells have 0, 0 and 1 episodes)
- Rollout: pending
