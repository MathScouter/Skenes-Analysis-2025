import pandas as pd
import matplotlib.pyplot as plt
from pybaseball import statcast_pitcher

# --- 1. データ取得 ---
# ポール・スキーンズ投手のID
skenes_id = 694973
# 2025年シーズンのデータを取得
df = statcast_pitcher('2025-03-01', '2025-11-30', skenes_id)

# --- 2. データ集計 ---
# 4シーム(FF)のみ抽出
ff_data = df[df['pitch_type'] == 'FF'].copy()

# イニングごとの平均球速 (mph)
v_mph = ff_data.groupby('inning')['release_speed'].mean()

# イニングごとの平均投球数
# 各試合(game_pk)・各イニングの投球数を計算し、その平均を出す
pitch_counts = df.groupby(['game_pk', 'inning']).size().reset_index(name='count')
avg_pitches = pitch_counts.groupby('inning')['count'].mean()

# --- 3. グラフ作成 ---
fig, ax1 = plt.subplots(figsize=(12, 7))

# --- 棒グラフ: 平均投球数 (左第1軸) ---
bars = ax1.bar(avg_pitches.index, avg_pitches.values, color='teal', alpha=0.2, label='Avg Pitch Count')
ax1.set_xlabel('Inning')
ax1.set_ylabel('Pitch Count (Bars)', color='teal')
ax1.set_xticks(avg_pitches.index)  # 全イニングを表示

# --- 折れ線グラフ: 平均球速 mph (右第1軸) ---
ax2 = ax1.twinx()
line, = ax2.plot(v_mph.index, v_mph.values, color='crimson', marker='o', linewidth=3, label='Avg Velocity (mph)')
ax2.set_ylabel('Velocity (mph)', color='crimson')

# --- 右第2軸: Velocity (km/h) ---
ax3 = ax1.twinx()
# 軸の位置を外側にずらす
ax3.spines['right'].set_position(('outward', 60))
ax3.set_ylabel('Velocity (km/h)', color='darkred')

# 重要: mph軸の範囲に合わせてkm/h軸を同期させる (1 mph = 1.60934 km/h)
y_min, y_max = ax2.get_ylim()
ax3.set_ylim(y_min * 1.60934, y_max * 1.60934)

# タイトルとレイアウト
plt.title('Paul Skenes 2025: Inning-by-Inning Performance', fontsize=15)

# 凡例を1つにまとめる
lines = [bars, line]
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='upper left')

fig.tight_layout()
plt.show()