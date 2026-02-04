import os
import sys

# 1. Manually add the Anaconda Library path to Windows DLL search
# This points specifically to where Anaconda stores SDL2.dll
conda_dll_path = r"F:\Anaconda\envs\gymenv\Library\bin"
if os.path.exists(conda_dll_path):
    os.add_dll_directory(conda_dll_path)
    os.environ["PATH"] = conda_dll_path + os.pathsep + os.environ["PATH"]

# 2. Now perform the imports
import ale_py
import gymnasium as gym
from stable_baselines3 import DQN
from stable_baselines3.common.atari_wrappers import AtariWrapper

# 3. Register the environments
gym.register_envs(ale_py)

ENV_NAME = "ALE/Pong-v5"   # you can change to Breakout, SpaceInvaders, etc.
TRAIN_TIMESTEPS = 100_000   # increase later for better performance
WATCH_EPISODES = 10


def make_env(render_mode=None):
    env = gym.make(ENV_NAME, render_mode=render_mode)
    env = AtariWrapper(env)  # does frame-skip, resize, grayscale, frame stack etc.
    return env


if __name__ == "__main__":

    # ---------- TRAIN ----------
    env = make_env(render_mode=None)

    model = DQN(
        "CnnPolicy",
        env,
        verbose=1,
        buffer_size=100_000,
        learning_starts=10_000,
        batch_size=32,
        gamma=0.99,
        train_freq=4,
        target_update_interval=10_000,
        exploration_fraction=0.1,
        exploration_final_eps=0.01,
        tensorboard_log="./tb_logs/",
    )

    model.learn(total_timesteps=TRAIN_TIMESTEPS)
    model.save("dqn_pong_model")

    env.close()


    # ---------- WATCH 10 EPISODES ----------
    watch_env = make_env(render_mode="human")

    model = DQN.load("dqn_pong_model")

    for ep in range(WATCH_EPISODES):
        obs, info = watch_env.reset()
        done = False
        total_reward = 0

        while not done:
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, info = watch_env.step(action)
            total_reward += reward
            done = terminated or truncated

        print(f"Episode {ep+1}/{WATCH_EPISODES} reward = {total_reward}")

    watch_env.close()
