\# Atari DQN (Stable-Baselines3 + Gymnasium ALE)



This project runs a **Deep Q-Network (DQN)** agent on an **Atari environment** using:



**- Gymnasium**

**- ALE (Arcade Learning Environment)**

**- Stable-Baselines3**

**- PyTorch**



It is mainly for learning/understanding how Atari environments work and how DQN is implemented.



---



\## 📌 What this project does



\- Creates an Atari environment (example: Pong, Breakout, etc.)

\- Applies Atari wrappers (frame skipping, resizing, grayscale, frame stacking)

\- Trains a DQN agent using experience replay + target network

\- Logs training results (optional TensorBoard)



---



\## 🧰 Requirements



\### 1) Create conda environment (recommended)



bash

conda create -n gymenv python=3.10 -y

conda activate gymenv



\### 2) Install dependencies



\#### Install Gymnasium + Atari (ALE)



bash

conda install -c conda-forge gymnasium-atari -y



\#### Install Stable-Baselines3 + PyTorch



bash

pip install stable-baselines3 torch torchvision torchaudio





\#### Install extra useful packages



bash

pip install opencv-python tensorboard





---



\## 🎮 Installing Atari ROMs (Required)



Atari environments will not run unless ROMs are installed.



\### Install AutoROM



bash

pip install autorom





\### Download and install ROMs (accept license)



bash

python -m AutoROM --accept-license





If that command fails, try:



bash

python -m autorom --accept-license





> After this, Gymnasium should be able to register 'ALE/...' environments.



---



\## ✅ Verify Atari environments are registered



Run this Python snippet:



py

import gymnasium as gym



print("ALE/Pong-v5" in gym.registry)



Expected output:



True





---



\## ▶️ How to run the code



Example:



bash

python atari.py





---



\## 🧠 Common Errors \& Fixes



\### ❌ `Namespace ALE not found`



This means Atari environments are not registered.



Fix:



bash

conda install -c conda-forge gymnasium-atari -y

pip install autorom

python -m AutoROM --accept-license





---



\### ❌ `No module named stable\_baselines3`



Install it:



```bash

pip install stable-baselines3

```



---



\### ❌ `MuJoCo not installed`



MuJoCo is NOT needed for Atari.

Ignore it unless you are running MuJoCo environments.



---



\## 📂 Project Structure



```

.

├── atari.py              # main training script

├── README.md             # documentation

└── requirements.txt      # optional dependency list

```



---



\## 📌 Notes



\* Atari training is slow on CPU. GPU is recommended.

\* DQN works well on simpler Atari games, but may need tuning.

\* You can change the environment name inside `atari.py`.



Example env IDs:



\* 'ALE/Pong-v5'

\* 'ALE/Breakout-v5'

\* 'ALE/SpaceInvaders-v5'



---



\## 📊 TensorBoard (Optional)



If logging is enabled in code:



bash

tensorboard --logdir logs/





Then open the shown link in browser.



---



\## ✨ Credits



\* Stable-Baselines3 by DLR-RM

\* Gymnasium by Farama Foundation

\* Atari ALE environment



\## Demo Screenshot

\## Gameplay Screenshot

!\[Atari Gameplay](assets/game.jpeg)







