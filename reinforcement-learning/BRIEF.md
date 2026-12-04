# 任務說明：Reinforcement Learning（Stanford CS234, Spring 2024）隨堂筆記

> 建立：2026-12-04

## 範圍

- 播放清單：<https://www.youtube.com/playlist?list=PLoROMvodv4rN4wG6Nk6sNpTEbuOSosZdX>（16 部）
- 課程網站（Spring 2024 封存）：<https://web.stanford.edu/class/archive/cs/cs234/cs234.1246/modules.html>
  - 現行網站 <https://web.stanford.edu/class/cs234/modules.html> 是 Winter 2026，講次編號和內容都對不上影片，**不用**。
- 講者：Emma Brunskill。真人上課錄影，有學生提問；每講開頭有「Refresh Your Understanding」小題讓學生討論。
- 客座：第 09 集後半 DPO（Rafael Rafailov、Archit Sharma、Eric Mitchell）；第 15 集 16:45 起 Dan Webber（倫理／value alignment）。
- **16 部全做**。一部影片 = 一份筆記，檔名 `<序號>-<英文主題>.md`，小寫、連字號。
- 順序：先做**第 01 集**當樣品 → OK 才批次做，每批 3–4 集。

### 集數 ↔ 講義對應（已對過講義封面與逐字稿開頭）

影片第 N 集 = 2024 講義 Lecture N，一對一。**YouTube 標題有三集寫錯**，以講義為準。

| 集 | YouTube 標題 | 實際內容（講義標題） | 講義 | SB／BA | 檔名 |
|---|---|---|---|---|---|
| 01 | Introduction | Introduction to RL | lecture1 | SB Ch.1 | `01-introduction.md` |
| 02 | Tabular MDP Planning | Making Sequences of Good Decisions Given a Model | lecture2 | SB Ch.3、§4.1–4.4 | `02-tabular-mdp-planning.md` |
| 03 | Policy Evaluation | Model-Free Policy Evaluation | lecture3 | SB §5.1、§5.5、§6.1–6.3 | `03-model-free-policy-evaluation.md` |
| 04 | Q learning and Function Approximation | Model Free Control and Function Approximation | lecture4 | SB §5.2、§5.4、§6.4–6.5、§6.7 | `04-model-free-control-function-approximation.md` |
| 05 | Policy Search 1 | Policy Gradient I | lecture5 | SB Ch.13 | `05-policy-gradient-1.md` |
| 06 | Policy Search 2 | Policy Gradient II（advanced PG） | lecture6 | SB Ch.13 | `06-policy-gradient-2.md` |
| 07 | Policy Search 3 | Policy Gradients and Imitation Learning | lecture7 | SB Ch.13 | `07-policy-gradient-imitation-learning.md` |
| 08 | ~~Offline RL 1~~ | **Imitation Learning and RLHF** | lecture8 | 無指定 | `08-imitation-learning-rlhf.md` |
| 09 | Guest Lecture on DPO | RLHF + DPO 客座 | lecture9 + dpo_slides | 無指定 | `09-rlhf-dpo-guest.md` |
| 10 | ~~Offline RL 3~~ | **Batch / Offline RL Policy Evaluation & Optimization** | lecture10 | 無指定 | `10-offline-rl.md` |
| 11 | Exploration 1 | Fast RL I（多臂吃角子老虎機） | lecture11 | BA §7.1 | `11-fast-rl-1.md` |
| 12 | Exploration 2 | Fast RL II | lecture12 | BA（§7.1、Ch.35 視內容） | `12-fast-rl-2.md` |
| 13 | Exploration 3 | Fast RL III | lecture13 | BA（Ch.35 視內容） | `13-fast-rl-3.md` |
| 14 | Multi-Agent Game Playing | Monte Carlo Tree Search（AlphaGo） | lecture14 | 可參考 SB §8.11、§16.6 | `14-monte-carlo-tree-search.md` |
| 15 | Emma Brunskill & Dan Webber | Rewards in RL ＋ Webber 倫理客座 | lecture15 + Webber .pptx | 無指定 | `15-rewards-value-alignment.md` |
| 16 | ~~Value Alignment~~ | **Review and Wrap Up**（含 quiz 檢討） | lecture_last（只有課前版） | 無指定 | `16-review-wrap-up.md` |

第 11–13 集主題的細分，做大綱時再依講義確認後補進這張表。

## 1. Purpose（用途）

給自己自學、複習用。看完筆記就懂這一集，不用重看影片。

- 講者口頭多講、講義和課本沒有的，標 `【口頭】`。
- 遇到演算法（value iteration、Q-learning、REINFORCE、PPO、DPO、UCB……），寫清楚：**解什麼問題、更新式、每個符號的意思、收斂性或保證、需要的假設**。
- 推導（Bellman 方程、policy gradient theorem、regret bound……）一步一步寫完整。
- 速查表放**公式＋推導的關鍵一步**。

## 2. Situation（背景）

- 英文授課，筆記用**繁體中文**，術語第一次出現附英文。16 集，每集約 68–80 分鐘。
- **逐字稿**：YouTube 人工上傳字幕（語言碼 `en-US`，標點完整），用 `yt-dlp` 抓。`.vtt` 在 `_work/subs/`，帶時間點的純文字在 `_work/txt/<序號>.txt`。字幕把數學聽錯或寫 `[INAUDIBLE]` 的地方用 `⚠️ 逐字稿缺字` 標。
- **講義**：Spring 2024 PDF，在 `_work/refs/slides/`。**優先用課後版 `lectureNpost.pdf`**：Brunskill 上課直接在投影片上手寫，課後版就是「板書」。講者說「如這張圖」「這裡寫的」時對照課後版重建，重建不出來寫「待補」。課後版缺頁或看不清才看課前版 `lectureNpre.pdf`。第 16 集只有課前版（`lecture_last_post.pdf` 官網 404）。標 `【講義補充】`。
- **課本**：
  - Sutton & Barto《Reinforcement Learning: An Introduction》2nd ed.（2020 版 PDF），`_work/refs/sutton-barto-rl-2nd.pdf`，簡稱 **SB**。**PDF 頁碼 = 書頁 + 22**（已驗：書 p.2 = PDF p.24、書 p.278 = PDF p.300）。文字層抽成 `_work/sb.txt`。
  - Lattimore & Szepesvári《Bandit Algorithms》，`_work/refs/lattimore-bandit-algorithms.pdf`，簡稱 **BA**，用在第 11–13 集。**PDF 頁碼 = 書頁 + 9**（已驗：書 p.11 = PDF p.20）。文字層抽成 `_work/ba.txt`。
  - 都標 `【課本補充】`，並寫出 SB／BA 與章節。
- **讀者**：會線性代數、機率、基本最佳化；**沒學過 RL**。深度學習只假設知道「神經網路是可微的函數近似器」，DQN、PPO 等用到的技巧（replay buffer、target network、clipping……）第一次出現要解釋。
- 與 `../optimal-control/` 的 07（Dynamic Programming）、09（Stochastic DP）可互相連結（MDP、Bellman 方程），不當事實來源。
- 下載 Stanford 的檔案：系統 CA 清單缺 SSL.com 2022 根憑證，`curl` 要加 `--cacert ~/.local/lib/python3.11/site-packages/certifi/cacert.pem`（不要用 `-k`）。

## 3. Inputs（資料）

1. **主要**：該集逐字稿。骨架照影片順序。
2. **次要**：2024 課後講義（必要時課前版）；SB 照上表章節；BA §7.1、Ch.35（第 11–13 集）。
3. **論文**：只用講義或講者**明確點名**的（例如 DQN、TRPO／PPO、DPO、AlphaGo）。要用時再下載到 `_work/refs/papers/`，標 `【論文補充】`並寫明哪篇。抓不到就寫「待補」。
4. **不用**：網路上其他筆記、部落格、Spinning Up 之類教學、David Silver 的課（避免符號混用）、Winter 2026 講義。
5. 沒有指定讀物的集數（08–10、14–16）→ 只靠逐字稿＋講義＋點名論文；SB 剛好有對應章節可以用，註明章節。
6. 查不到 → 寫「待補」，不要編。來源衝突（例如講義與 SB 符號不同）→ 兩邊並列，標明出處。

## 4. Limits（不能做）

- 只寫該集講到的；講者跳過的講義頁或 SB 內容**不補**，只寫一行「講義 p.x／SB §x.y 還有 ○○，本集沒講」。
- 不整段抄講義、課本或論文。
- **不寫程式碼**；演算法用虛擬碼式步驟（編號清單＋更新式）。
- 作業（Assignment）、quiz、期中考題不做解答；課堂上對作業的提示可用 `【口頭】` 帶一句。第 16 集的 quiz 檢討：只寫課堂上真的講的解法。
- Refresh Your Understanding／Check Your Understanding：**題目照錄，答案只寫課堂公布的**；沒公布 → 先寫「以下**不是逐字稿內容**」再給推論。
- `【Q&A】` 只寫逐字稿裡真的有的學生提問。
- 倫理、value alignment 段落（第 15 集）照講者論點整理，**不加自己的立場或評論**。
- ⚠️ 待確認項沒查清楚不能刪。
- 數學語法照 `lecture-notes` skill 的 Typst 相容規則。
- 沒問過不 commit、不 push。

## 5. Done-when（完成條件）

- 準備階段（已完成 2026-12-04）：16 集字幕、2024 講義、SB、BA 都已下載；集數對應表已定案。
- 第 01 集先交目錄大綱 → 確認 OK 才寫全文，當樣品；樣品確認後每批 3–4 集，每集仍先交大綱。
- 結構照 `lecture-notes` 的 `TEMPLATE.md`。
- 進度檔：`PROGRESS.md`；每集做完更新狀態與待確認數。
- 16 部都完成 = 任務完成。
