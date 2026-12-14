---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 20
lecture: 11/1-1（第八週第一節）
date: 11/1
video: https://youtu.be/YcAe0qUfToQ
notes: 講義 `TFW7.pdf`（VII-D Basis Expansion & 附錄十 Compressive Sensing and Matching Pursuit）pp. 221–224, 229–236（筆跡檔 `TFW_Write4.pdf` pp. 221–222, 231, 233–234）；`TFW8.pdf`（VIII. Motions on the Time-Frequency Distribution）p. 237（僅預告）
---

# 第 20 集 · 11/1-1：時變基底展開、匹配追蹤、基底追蹤與壓縮感知 [▶ 影片](https://youtu.be/YcAe0qUfToQ)

← 上一集：[19](19-s-transform-and-generalized-s-transform.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[21](21-tf-plane-motions-shifting-scaling-shearing.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 20 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（34:19，whisper large-v3-turbo）＋ 講義 `TFW7.pdf` pp. 221–224, 229–236、`TFW_Write4.pdf` pp. 221–222, 231, 233–234、`TFW8.pdf` p. 237
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時變基底展開（time-variant basis expansion）」聽成「臺貝典的 Basis 培訊」，「傅立葉級數（Fourier series）」聽成「弗利的心理詞／伏地的心理詞／福利爾菲奇詞／復帖系里士」，「振幅」聽成「政府」，「相位（phase）」聽成「配置」，「瞬時頻率」聽成「順時領域／順勢平均」，「高斯函數」聽成「高尸函數／高式函數」，「atom」聽成「AT／A等／黑肯／ATM／ATON」，「chirplet」聽成「Shift」，「$\eta$」聽成「一塔／一堂」，「compressive sensing」聽成「concreation／concredit sensing／很可以三型／卡克里生型／堪貴申請」，「non-orthogonal」聽成「Nacta Fono」，「butterfly」聽成「巴克福愛」，「matching pursuit」聽成「Nation合數／Match可數／Mansion可數／原均可樹」，「greedy algorithm（貪婪法）」聽成「VD-Agrin／泡立法／3D-Agrim」，「basis pursuit」聽成「Basis可數／basic本數」，「inner product」聽成「Ener per 2／in-up alert」，「$x_r(t)$」聽成「SRT」，「$\phi_0, \phi_1$」聽成「Five0／80／Bi1」，「$\mu_0$」聽成「U0」，「norm」聽成「loan／Nope／弄」，「zero-order norm（$L_0$ norm）」聽成「little or the loan／Elo or DeLong／Dilow Order No／Neil or the Loan／Nedal Order」，「first-order norm（$L_1$ norm）」聽成「Fut or the law／front or the loan／分的order」，「second-order norm（$L_2$ norm）」聽成「check and order the loan／State Order」，「偏微分」聽成「編尾分」，「時頻分析大家族」聽成「士兵分析的大家族」。以下正文一律依講義還原為正確術語，僅關鍵誤聽另行標註。

> 這一集承接上一集結尾的**時變基底展開（Time-Variant Basis Expansion）**，系統性地介紹以**過完備、非正交多參數原子**（三參數原子與四參數 Chirplet）來稀疏表示訊號的核心想法與三大計算瓶頸，接著以**壓縮感知（Compressive Sensing）**的最佳化架構為主軸，完整比較兩種經典求解方法——基於 $L_0$ 範數的**匹配追蹤（Matching Pursuit）**貪婪演算法，以及將 $L_0$ 鬆弛為凸的 $L_1$ 範數的**基底追蹤（Basis Pursuit）**——最後為「時頻分析大家族」（第七章）收尾，並預告下一單元「時頻平面上的運動」（第八章）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回顧：時變基底展開與多參數原子（3-Parameter Atom 與 Chirplet）](#1-回顧時變基底展開與多參數原子3-parameter-atom-與-chirplet)
  - [1.1 傅立葉級數基底的兩大限制](#11-傅立葉級數基底的兩大限制)
  - [1.2 三參數原子（Three-Parameter Atoms）](#12-三參數原子three-parameter-atoms)
  - [1.3 四參數原子／Chirplet（Four-Parameter Atoms）](#13-四參數原子chirpletfour-parameter-atoms)
  - [1.4 逼近效能實例對比：31 項傅立葉級數 vs. 3 項三參數原子](#14-逼近效能實例對比31-項傅立葉級數-vs-3-項三參數原子)
- [2. 過完備多參數原子的三大問題與壓縮感知的實務瓶頸](#2-過完備多參數原子的三大問題與壓縮感知的實務瓶頸)
  - [2.1 問題一：字典規模爆炸與計算複雜度](#21-問題一字典規模爆炸與計算複雜度)
  - [2.2 問題二：非正交性（Non-Orthogonality）的直觀證明](#22-問題二非正交性non-orthogonality的直觀證明)
  - [2.3 問題三：缺乏快速演算法](#23-問題三缺乏快速演算法)
- [3. 方法一：匹配追蹤（Matching Pursuit）與貪婪演算法](#3-方法一匹配追蹤matching-pursuit與貪婪演算法)
  - [3.1 壓縮感知要解的三個 $L_0$ 最佳化問題](#31-壓縮感知要解的三個-l_0-最佳化問題)
  - [3.2 Matching Pursuit 演算法流程與投影推導](#32-matching-pursuit-演算法流程與投影推導)
  - [3.3 計算量估算與非最佳性](#33-計算量估算與非最佳性)
- [4. 廣義範數（$L_\alpha, L_2, L_0, L_1$）與最佳化難度](#4-廣義範數l_alpha-l_2-l_0-l_1與最佳化難度)
  - [4.1 $L_\alpha$ 範數與 $L_2$ 範數](#41-l_alpha-範數與-l_2-範數)
  - [4.2 $L_0$ 範數的極限定義、物理意義與壓縮動機](#42-l_0-範數的極限定義物理意義與壓縮動機)
  - [4.3 為何 $L_2$ 最容易最佳化，而 $L_0$ 極難最佳化？](#43-為何-l_2-最容易最佳化而-l_0-極難最佳化)
- [5. 方法二：基底追蹤（Basis Pursuit）與 $L_1$ 範數鬆弛](#5-方法二基底追蹤basis-pursuit與-l_1-範數鬆弛)
  - [5.1 $L_1$ 範數的定義與凸性](#51-l_1-範數的定義與凸性)
  - [5.2 Basis Pursuit 的三個 $L_1$ 最佳化問題](#52-basis-pursuit-的三個-l_1-最佳化問題)
  - [5.3 壓縮感知參考文獻導覽](#53-壓縮感知參考文獻導覽)
- [6. 第七章總結與預告：時頻平面上的運動](#6-第七章總結與預告時頻平面上的運動)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧：傅立葉級數的限制、三參數與四參數（Chirplet）原子 | [▶ 00:00](https://youtu.be/YcAe0qUfToQ?t=0) | `TFW7.pdf` pp. 221–224, 229；`TFW_Write4.pdf` pp. 221–222 |
| 訊號逼近範例比較（31 項 Fourier vs. 3 項三參數原子） | [▶ 06:28](https://youtu.be/YcAe0qUfToQ?t=388) | `TFW7.pdf` p. 230 |
| 多參數原子的三大問題（字典規模、非正交性、無快速演算法） | [▶ 08:01](https://youtu.be/YcAe0qUfToQ?t=481) | `TFW7.pdf` p. 229（延伸分析） |
| 方法一：Matching Pursuit（貪婪演算法）流程與內積次數分析 | [▶ 14:28](https://youtu.be/YcAe0qUfToQ?t=868) | `TFW7.pdf` pp. 231–232 |
| 廣義範數（$L_\alpha, L_2, L_0$）與壓縮感知的 $L_0$ 最佳化問題 | [▶ 20:43](https://youtu.be/YcAe0qUfToQ?t=1243) | `TFW7.pdf` pp. 231, 234；`TFW_Write4.pdf` pp. 231, 234 |
| 方法二：Basis Pursuit（改採 $L_1$ 範數）與參考文獻 | [▶ 30:57](https://youtu.be/YcAe0qUfToQ?t=1857) | `TFW7.pdf` pp. 233–236；`TFW_Write4.pdf` pp. 233–234 |
| 時頻分析大家族收尾與第八章預告（時頻平面上的運動） | [▶ 33:35](https://youtu.be/YcAe0qUfToQ?t=2015) | `TFW8.pdf` p. 237（僅預告） |

---

## 1. 回顧：時變基底展開與多參數原子（3-Parameter Atom 與 Chirplet）

[▶ 00:00](https://youtu.be/YcAe0qUfToQ?t=0)

本集開場承接上一集結尾介紹的**時變基底展開（time-variant basis expansion）**（`TFW7.pdf` pp. 221–224, 229），核心思想是將訊號寫成一組一般化基底函數 $\varphi_m\left(t\right)$ 的線性組合：

$$
x\left(t\right) \approx \sum_{m=1}^{M} a_m \varphi_m\left(t\right)
$$

並在固定項數 $M$ 下使均方逼近誤差（approximation error）最小：

$$
\text{approximation error} = \int_{-\infty}^{\infty} \left|x\left(t\right) - \sum_{m=1}^{M} a_m \varphi_m\left(t\right)\right|^2 dt
$$

### 1.1 傅立葉級數基底的兩大限制

[▶ 00:40](https://youtu.be/YcAe0qUfToQ?t=40) 傳統工程數學中的**傅立葉級數（Fourier series）**使用複指數基底 $\varphi_m\left(t\right) = \exp\!\left(j2\pi f_m t\right)$（其中 $f_m = m/T$，見 `TFW7.pdf` p. 221）：

$$
x\left(t\right) \approx \sum_{m=1}^{M} a_m \exp\!\left(j2\pi f_m t\right), \qquad a_m = \frac{\left\langle x\left(t\right), \varphi_m\left(t\right)\right\rangle}{\left\langle \varphi_m\left(t\right), \varphi_m\left(t\right)\right\rangle} = \frac{1}{T}\int_{0}^{T} x\left(t\right)\exp\!\left(-j2\pi f_m t\right) dt
$$

雖然傅立葉基底具備許多優美性質（完備、正交、可快速計算），但在分析真實自然界訊號時有兩個不切實際的限制：

1. **振幅永遠恆定為 $1$**（[▶ 01:13](https://youtu.be/YcAe0qUfToQ?t=73)，`TFW_Write4.pdf` p. 221 註記 $\left|\varphi_m\left(t\right)\right| = 1$）：無論時間 $t$ 從 $-\infty$ 到 $+\infty$，基底振幅始終不變；但自然界絕大多數訊號只在有限時間區間出現。
2. **瞬時頻率永遠固定不變**（[▶ 01:44](https://youtu.be/YcAe0qUfToQ?t=104)）：每個基底的瞬時頻率恆為常數 $f_m$；然而 chirp 訊號、語音、都卜勒效應（Doppler effect）訊號與電磁波訊號等，其瞬時頻率皆會隨時間劇烈變動。

### 1.2 三參數原子（Three-Parameter Atoms）

[▶ 02:22](https://youtu.be/YcAe0qUfToQ?t=142) 為克服振幅永遠固定的問題，Mallat 與 Zhang 於 1993 年提出**三參數原子（three-parameter atoms）**（`TFW7.pdf` p. 222）：

$$
x\left(t\right) \approx \sum a_{t_0, f_0, \sigma}\, \varphi_{t_0, f_0, \sigma}\left(t\right)
$$

其中單一原子定義為在傳統傅立葉基底上乘上一個高斯包絡（Gaussian envelope）：

$$
\varphi_{t_0, f_0, \sigma}\left(t\right) = \frac{2^{1/4}}{\sigma^{1/2}} \exp\!\left(j2\pi f_0 t\right) \exp\!\left(-\frac{\pi\left(t - t_0\right)^2}{\sigma^2}\right)
$$

三個參數各自的物理意義：
- $t_0$：控制原子的**中心時間（central time）**，振幅在 $t = t_0$ 附近最大，遠離 $t_0$ 則衰減趨近於 $0$（`TFW_Write4.pdf` p. 222 畫出以 $t_0$ 為中心的高斯鐘形曲線 $\left|\varphi_{t_0, f_0, \sigma}\left(t\right)\right|$）；
- $f_0$：控制原子的**頻率（frequency）**；
- $\sigma$：控制**縮放因子（scaling factor）**，決定高斯窗的時間寬度。

> **係數 $\dfrac{2^{1/4}}{\sigma^{1/2}}$ 的作用（單位能量正規化驗證）**：令 $u = \dfrac{\sqrt{2\pi}\left(t - t_0\right)}{\sigma}$（故 $dt = \dfrac{\sigma}{\sqrt{2\pi}}\,du$），則
> $$
> \int_{-\infty}^{\infty} \left|\varphi_{t_0, f_0, \sigma}\left(t\right)\right|^2 dt = \frac{\sqrt{2}}{\sigma} \int_{-\infty}^{\infty} \exp\!\left(-\frac{2\pi\left(t - t_0\right)^2}{\sigma^2}\right) dt = \frac{\sqrt{2}}{\sigma} \cdot \frac{\sigma}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{-u^2}\,du = \frac{1}{\sqrt{\pi}} \cdot \sqrt{\pi} = 1.
> $$
> 因此每個三參數原子都已正規化（normalized）為單位能量，便於後續匹配追蹤的內積比較。

[▶ 03:54](https://youtu.be/YcAe0qUfToQ?t=234) 從時頻圖來看（`TFW7.pdf` p. 224 圖 (a) vs. 圖 (b)）：
- 傅立葉基底是一條貫穿整個時間軸的水平亮帶；
- 三參數原子則收斂為集中在 $t_0$ 附近的**水平橢圓亮斑**——振幅會隨時間改變，但其**瞬時頻率仍然是固定的常數 $f_0$**。

### 1.3 四參數原子／Chirplet（Four-Parameter Atoms）

[▶ 04:24](https://youtu.be/YcAe0qUfToQ?t=264) 為讓基底的瞬時頻率也能隨時間改變，Bultan（1999）進一步提出**四參數原子（four-parameter atoms）**，又稱為 **Chirplet**（`TFW7.pdf` p. 223）：

$$
x\left(t\right) \approx \sum a_{t_0, f_0, \sigma, \eta}\, \varphi_{t_0, f_0, \sigma, \eta}\left(t\right)
$$

$$
\varphi_{t_0, f_0, \sigma, \eta}\left(t\right) = \frac{2^{1/4}}{\sigma^{1/2}} \exp\!\left(j2\pi\left(f_0 t + \frac{\eta}{2}t^2\right) - \frac{\pi\left(t - t_0\right)^2}{\sigma^2}\right)
$$

（註：講義 `TFW7.pdf` p. 223 第二行左側下標少印了 $\eta$，完整記號為 $\varphi_{t_0, f_0, \sigma, \eta}\left(t\right)$；且因二次相位因子 $\exp\!\left(j\pi\eta t^2\right)$ 模長恆為 $1$，此原子同樣維持單位能量。）

新增的第四個參數 $\eta$ 控制 **chirp rate（調頻斜率）**，四參數總覽為：
- $t_0$：中心時間（central time）；
- $f_0$：起始頻率（initial frequency）；
- $\sigma$：縮放因子（scaling factor）；
- $\eta$：調頻斜率（chirp rate）。

[▶ 04:54](https://youtu.be/YcAe0qUfToQ?t=294)–[▶ 05:27](https://youtu.be/YcAe0qUfToQ?t=327) **瞬時頻率推導**：此時相位函數為二次多項式

$$
\phi\left(t\right) = 2\pi\left(f_0 t + \frac{\eta}{2}t^2\right)
$$

對 $t$ 微分再除以 $2\pi$，即得其瞬時頻率為一次線性函數：

$$
f_{\text{inst}}\left(t\right) = \frac{1}{2\pi}\frac{d\phi\left(t\right)}{dt} = \frac{1}{2\pi} \cdot 2\pi\left(f_0 + \eta t\right) = f_0 + \eta t
$$

只要 $\eta \neq 0$，瞬時頻率便會隨時間線性變化；在時頻圖上（`TFW7.pdf` p. 224 圖 (c)）呈現為一個集中在 $t_0$ 附近的**傾斜橢圓亮斑**，斜率由 $\eta$ 決定。

> 【講義補充】`TFW7.pdf` pp. 225–228 另介紹了第三種基底展開——**扁長球面波函數（Prolate Spheroidal Wave Functions, PSWF）**，可最大化有限時間與有限頻率區間內的能量保留比，本集課堂未講。

### 1.4 逼近效能實例對比：31 項傅立葉級數 vs. 3 項三參數原子

[▶ 06:28](https://youtu.be/YcAe0qUfToQ?t=388) 檢視講義 `TFW7.pdf` p. 230 的實例：圖中藍色曲線為帶些許雜訊的原始訊號（主要能量集中在有限時間區間內），分別用兩種基底展開：

| 展開方法 | 使用項數 | 展開式／圖示線色 | 正規化均方根誤差（Normalized Root Square Error） |
|---|---|---|---|
| **三參數原子** | **3 項** | 紅線：$3 e^{-0.2\pi\left(t-5\right)^2} + 2.5 e^{-0.4\pi\left(t-8\right)^2 + j2\pi t} + 2.5 e^{-0.4\pi\left(t-8\right)^2 - j2\pi t}$ | **$0.39\%$**（口頭約 $0.4\%$） |
| **傅立葉級數** | **31 項** | 綠線 | **$3.22\%$**（口頭約 $3\%$） |

[▶ 06:59](https://youtu.be/YcAe0qUfToQ?t=419) **為何三參數原子只需 3 項就遠勝 31 項傅立葉級數？** 因為原訊號除了雜訊之外，主要成分皆為時間範圍有限的局部波形；傅立葉基底的振幅遍布整個時間軸，與訊號結構不合；而三參數原子本身具有高斯包絡（時間區域化），各成分的物理性質與原訊號高度吻合，因此用極少量的基底就能達到極高的逼近精度。

---

## 2. 過完備多參數原子的三大問題與壓縮感知的實務瓶頸

[▶ 08:01](https://youtu.be/YcAe0qUfToQ?t=481)

既然三參數、四參數原子可以用更少的項數達到更高的精度，為何實務上沒有全面取代傅立葉級數？本集點出多參數原子（即**過完備且非正交基底集合，over-complete and non-orthogonal basis set**，`TFW7.pdf` p. 229）面臨的三大根本問題。

### 2.1 問題一：字典規模爆炸與計算複雜度

[▶ 08:32](https://youtu.be/YcAe0qUfToQ?t=512) 參數一多，候選原子（字典 dictionary）的總數會以**乘積方式**急劇暴增：

- **傅立葉級數**（1 個參數 $f$）：若 $f$ 有 $1{,}000$ 種選擇 $\implies$ 共 $1{,}000$ 個基底。
- **三參數原子**（$f_0, t_0, \sigma$）：假設 $f_0$ 有 $1{,}000$ 種、$t_0$ 有 $100$ 種、$\sigma$ 僅限 $10$ 種選擇 $\implies$ 候選原子總數為
  $$
  1{,}000 \times 100 \times 10 = 1{,}000{,}000 = 10^6\text{ 個}
  $$
- **四參數原子（Chirplet）**（再加 $\eta$）：若 $\eta$ 也取 $10$ 種選擇 $\implies$ 候選原子總數立刻變成
  $$
  1{,}000 \times 100 \times 10 \times 10 = 10{,}000{,}000 = 10^7\text{ 個}
  $$

[▶ 09:35](https://youtu.be/YcAe0qUfToQ?t=575)–[▶ 10:06](https://youtu.be/YcAe0qUfToQ?t=606) 參數越多，訊號分析固然越靈活，但搜尋與分解的**計算複雜度（computational complexity）**也成指數倍攀升。

> 【口頭】近年來以過完備一般化基底為核心的**壓縮感知（compressive sensing）**理論在學術論文中非常流行（甚至被廣泛應用於特徵擷取與影像處理等研究），但在**民生產品**中的實際應用仍不多，最主要的原因就是**計算量過大**的瓶頸。

### 2.2 問題二：非正交性（Non-Orthogonality）的直觀證明

[▶ 11:19](https://youtu.be/YcAe0qUfToQ?t=679) 傅立葉級數的基底彼此**正交（orthogonal）**（`TFW7.pdf` p. 229、`TFW_Write4.pdf` p. 221）：

$$
\int \exp\!\left(j2\pi f_m t\right)\overline{\exp\!\left(j2\pi f_n t\right)}\,dt = 0 \qquad \text{if } f_m \neq f_n
$$

正交性使得每個展開係數可直接靠單次內積獨立算出（互不干擾）：$\left\langle x, \varphi_n\right\rangle = \sum_m a_m \left\langle \varphi_m, \varphi_n\right\rangle = a_n \left\langle \varphi_n, \varphi_n\right\rangle$。

[▶ 11:50](https://youtu.be/YcAe0qUfToQ?t=710) 但多參數原子是**非正交（non-orthogonal）**的。課堂用一個極簡特例直接證明：

- 考慮三參數原子，固定 $f_0 = 0$ 與 $t_0 = 0$，只改變寬度參數 $\sigma_1 \neq \sigma_2$（$\sigma_1, \sigma_2 > 0$）：
  $$
  \varphi_{0,0,\sigma_1}\left(t\right) = \frac{2^{1/4}}{\sigma_1^{1/2}} \exp\!\left(-\frac{\pi t^2}{\sigma_1^2}\right) > 0, \qquad \varphi_{0,0,\sigma_2}\left(t\right) = \frac{2^{1/4}}{\sigma_2^{1/2}} \exp\!\left(-\frac{\pi t^2}{\sigma_2^2}\right) > 0
  $$
- 由於兩個不同寬度的高斯函數在整個實數軸上**處處嚴格為正**，它們相乘後的積分（內積）必定嚴格大於 $0$，絕不可能為 $0$：
  $$
  \left\langle \varphi_{0,0,\sigma_1}, \varphi_{0,0,\sigma_2}\right\rangle = \frac{\sqrt{2}}{\sqrt{\sigma_1 \sigma_2}} \int_{-\infty}^{\infty} \exp\!\left(-\pi\left(\frac{1}{\sigma_1^2} + \frac{1}{\sigma_2^2}\right) t^2\right) dt = \sqrt{\frac{2\sigma_1 \sigma_2}{\sigma_1^2 + \sigma_2^2}} > 0
  $$

因此，多參數原子集合不構成正交基底，無法套用傳統正交展開的獨立內積公式一次求出所有係數。

### 2.3 問題三：缺乏快速演算法

[▶ 12:28](https://youtu.be/YcAe0qUfToQ?t=748)–[▶ 13:28](https://youtu.be/YcAe0qUfToQ?t=808) 在數位訊號處理中，傅立葉轉換與傅立葉級數可以靠快速傅立葉轉換（FFT）的**蝶形架構（butterfly structure）**大幅降低運算量；但多參數原子既非正交、字典又過完備，**缺乏類似的快速演算法**來求取展開係數 $a_{t_0, f_0, \sigma}$。

> 【口頭】由於上述限制，目前在一般電腦上執行一個壓縮感知程式，往往需要跑超過半天（12 小時以上），這也是實務商品化仍須克服的主要門檻。

---

## 3. 方法一：匹配追蹤（Matching Pursuit）與貪婪演算法

[▶ 14:28](https://youtu.be/YcAe0qUfToQ?t=868)

既然過完備多參數原子既非正交又無快速演算法，當我們只拿到原始波形 $x\left(t\right)$（事先並不知道應該從 $10^6$ 個原子中挑哪 3 個、係數又是多少），該如何把 $x\left(t\right)$ 展開成少數原子的線性組合？實務上主要有兩種方法：**匹配追蹤（Matching Pursuit）**與**基底追蹤（Basis Pursuit）**。

### 3.1 壓縮感知要解的三個 $L_0$ 最佳化問題

設過完備且非正交的原子集合（字典）為 $\left\{b_0\left(t\right), b_1\left(t\right), b_2\left(t\right), \dots\right\}$，欲找係數向量 $c = \left[c_0, c_1, c_2, \dots\right]$ 使得展開盡可能**稀疏（sparse）**，也就是讓 $L_0$ 範數 $\left\|c\right\|_0$（係數 $c_m \neq 0$ 的個數，詳見第 4 節）越小越好。講義 `TFW7.pdf` p. 231 將壓縮感知要處理的問題分為三類：

- **Problem 1（無誤差最稀疏分解）**：最小化 $\left\|c\right\|_0$，使得
  $$
  x\left(t\right) = \sum_{m} c_m b_m\left(t\right)
  $$
- **Problem 2（給定誤差容忍度，找最少項數）**（`TFW_Write4.pdf` p. 231 紅線重點標註）：最小化 $\left\|c\right\|_0$，使得
  $$
  \int \left|x\left(t\right) - \sum_{m} c_m b_m\left(t\right)\right|^2 dt < \text{threshold}
  $$
- **Problem 3（固定項數 $M$，最小化逼近誤差）**：在 $\left\|c\right\|_0 = M$ 固定的條件下，最小化
  $$
  \int \left|x\left(t\right) - \sum_{m=1}^{M} c_m b_m\left(t\right)\right|^2 dt
  $$

（註：講義 `TFW7.pdf` pp. 231, 233 積分內寫為括號平方 $\left(\cdots\right)^2$，若訊號或原子為複數則一般寫為絕對值平方 $\left|\cdots\right|^2$，如 pp. 221, 232 所示。）

### 3.2 Matching Pursuit 演算法流程與投影推導

[▶ 14:59](https://youtu.be/YcAe0qUfToQ?t=899)–[▶ 16:39](https://youtu.be/YcAe0qUfToQ?t=999) **匹配追蹤（Matching Pursuit, MP）**本質上是一種**貪婪演算法（greedy algorithm）**，前提是所有候選原子 $b_m\left(t\right)$ 皆已正規化（normalized）為單位能量（`TFW7.pdf` p. 232）：

$$
\left|\int b_m\left(t\right) b_m^*\left(t\right) dt\right| = \int \left|b_m\left(t\right)\right|^2 dt = 1
$$

**核心假設**：在每一步中，與當前訊號（或殘差訊號）**內積（inner product）絕對值最大**的原子，就是最適合用來表示該訊號的原子。

> **為何是「內積絕對值最大」？（一步投影推導）**
> 給定當前殘差 $x_r\left(t\right)$ 與一個單位能量原子 $b_m\left(t\right)$（$\left\|b_m\right\|_2 = 1$），若以 $\mu b_m\left(t\right)$ 逼近 $x_r\left(t\right)$，其殘餘能量可展開配平為：
> $$
> \begin{aligned}
> \left\|x_r - \mu b_m\right\|_2^2 &= \left\|x_r\right\|_2^2 - \mu \left\langle b_m, x_r\right\rangle - \mu^* \left\langle x_r, b_m\right\rangle + \left|\mu\right|^2 \left\|b_m\right\|_2^2 \\
> &= \left\|x_r\right\|_2^2 - \left|\left\langle x_r, b_m\right\rangle\right|^2 + \left|\mu - \left\langle x_r, b_m\right\rangle\right|^2
> \end{aligned}
> $$
> 由上式立即可得兩個結論：
> 1. 選定 $b_m$ 後，使殘餘能量最小的係數就是正交投影係數 $\mu = \left\langle x_r, b_m\right\rangle = \int x_r\left(t\right) b_m^*\left(t\right) dt$；
> 2. 代入此最佳 $\mu$ 後，新的殘餘能量降為 $\left\|x_r\right\|_2^2 - \left|\left\langle x_r, b_m\right\rangle\right|^2$。因此要讓單步能量下降最多，必須挑選使 $\left|\int x_r\left(t\right) b_m^*\left(t\right) dt\right|$ 最大的原子 $b_m$。

[▶ 17:09](https://youtu.be/YcAe0qUfToQ?t=1029)–[▶ 19:10](https://youtu.be/YcAe0qUfToQ?t=1150) **Matching Pursuit 逐步演算法流程**（對應 `TFW7.pdf` p. 232 流程圖）：

1. **輸入與初始化**：輸入訊號 $x\left(t\right)$，設迭代計數器 $n = 0$，初始殘差訊號（residual signal）$x_r\left(t\right) = x\left(t\right)$。
2. **掃描所有原子找最大內積**：對字典中所有原子 $b_m\left(t\right)$ 計算內積，找出使下式達到最大值的索引 $m$：
   $$
   \left|\int x_r\left(t\right) b_m^*\left(t\right) dt\right|
   $$
3. **記錄選出的原子與係數**：
   $$
   \phi_n\left(t\right) = b_m\left(t\right), \qquad \mu_n = \int x_r\left(t\right) b_m^*\left(t\right) dt
   $$
   > **講義與課堂核對**：`TFW7.pdf` p. 232 流程圖中印的是 $\mu_n = \int x\left(t\right) b_m^*\left(t\right) dt$（少了殘差下標 $r$）。在 $n = 0$ 時 $x_r = x$ 兩者相同；但在 $n \ge 1$ 時，課堂口頭講解（[▶ 17:39](https://youtu.be/YcAe0qUfToQ?t=1059)–[▶ 18:10](https://youtu.be/YcAe0qUfToQ?t=1090)）與上述投影推導皆明確是以**當前殘差 $x_r\left(t\right)$** 與 $b_m\left(t\right)$ 做內積來決定投影係數 $\mu_n$。
4. **扣除投影，更新殘差與計數器**：將輸入／當前殘差減去它在 $\phi_n\left(t\right)$ 上的投影：
   $$
   x_r\left(t\right) \leftarrow x_r\left(t\right) - \mu_n \phi_n\left(t\right), \qquad n \leftarrow n + 1
   $$
5. **檢查終止條件**：
   - 若解 **Problem 1**：檢查是否 $x_r\left(t\right) = 0$；
   - 若解 **Problem 2**（課堂主要範例）：檢查殘差能量是否小於門檻 $\int \left|x_r\left(t\right)\right|^2 dt < \text{threshold}$；
   - 若解 **Problem 3**：檢查項數是否已達上限 $n = M$。
   - **若滿足（Yes）**：停止迴圈，輸出展開結果 $x\left(t\right) \approx \sum_m \mu_m \phi_m\left(t\right)$。
   - **若未滿足（No）**：將更新後的 $x_r\left(t\right)$ 送回步驟 2 繼續下一輪迭代。

### 3.3 計算量估算與非最佳性

[▶ 18:40](https://youtu.be/YcAe0qUfToQ?t=1120)–[▶ 20:12](https://youtu.be/YcAe0qUfToQ?t=1212) 回到 1.4 節的範例（假設三參數原子字典共有 $1{,}000{,}000$ 個原子）：

- 第一輪：對 $x\left(t\right)$ 做 $1{,}000{,}000$ 次內積，選出內積最大者定為 $\phi_0$（對應係數 $3$ 的高斯項）；
- 第二輪：對 $x_r\left(t\right)$ 與剩餘 $999{,}999$ 個原子做內積，選出 $\phi_1$；
- 第三輪：對更新後的 $x_r\left(t\right)$ 與剩餘 $999{,}998$ 個原子做內積，選出 $\phi_2$。
  > ⚠️ 逐字稿缺字：[▶ 18:40](https://youtu.be/YcAe0qUfToQ?t=1120) 原字幕「其實這兩個看起來，他們 Position 都是 2.5，那所以說應該是一樣大了」，應為「**coefficient（係數）**都是 $2.5$」（對應 `TFW7.pdf` p. 230 展開式後兩項的係數皆為 $2.5$，故兩者內積大小相同）。
- 即使只取 $3$ 個原子，總計也必須執行高達
  $$
  1{,}000{,}000 + 999{,}999 + 999{,}998 = 2{,}999{,}997\text{ 次內積}
  $$
- 實務上一般複雜訊號往往需要 $20$ 幾個甚至上百個原子才能精準逼近，內積運算次數將非常龐大，因此 Matching Pursuit **相當耗時**。

> 【講義補充】`TFW7.pdf` p. 232 右下角特別註明 **It is not optimal.**：由於 Matching Pursuit 屬於貪婪演算法，每一步只局部挑選單一最佳原子，並不保證能找到全域最稀疏或誤差最小的展開解。（此外，因原子間非正交，嚴格實作中下一輪仍可能對全字典計算內積，甚至重複選到同一個原子修正先前係數；課堂以每次少 $1$ 個估算是為了直觀呈現量級。）

---

## 4. 廣義範數（$L_\alpha, L_2, L_0, L_1$）與最佳化難度

[▶ 20:43](https://youtu.be/YcAe0qUfToQ?t=1243)

為了引出第二種方法**基底追蹤（Basis Pursuit）**，老師先從工程數學學過的範數（norm）出發，系統化定義**廣義範數（generalized norms）**（`TFW7.pdf` p. 234、`TFW_Write4.pdf` p. 234）。

### 4.1 $L_\alpha$ 範數與 $L_2$ 範數

[▶ 21:19](https://youtu.be/YcAe0qUfToQ?t=1279)–[▶ 24:55](https://youtu.be/YcAe0qUfToQ?t=1495) 設離散向量為 $x\left[n\right]$（$n = 0, 1, \dots, N-1$）：

1. **二階範數（$L_2$ norm，Second-order norm）**：即工程數學最熟悉的歐氏長度／距離（physical meaning: distance），將每個元素絕對值平方相加再開根號：
   $$
   \left\|x\left[n\right]\right\|_2 = \sqrt{\sum_{n=0}^{N-1} \left|x\left[n\right]\right|^2}
   $$
2. **廣義 $\alpha$ 階範數（$L_\alpha$ norm）**：將平方與開根號一般化為取 $\alpha$ 次方、加總後再開 $\alpha$ 次方根（即取 $1/\alpha$ 次方）：
   $$
   \left\|x\left[n\right]\right\|_\alpha = \left(\sum_{n=0}^{N-1} \left|x\left[n\right]\right|^\alpha\right)^{1/\alpha}
   $$

### 4.2 $L_0$ 範數的極限定義、物理意義與壓縮動機

[▶ 24:55](https://youtu.be/YcAe0qUfToQ?t=1495)–[▶ 28:51](https://youtu.be/YcAe0qUfToQ?t=1731) 令 $\alpha \to 0$ 並取 $\left(L_\alpha\text{ norm}\right)^\alpha$ 的極限，可定義**零階範數（$L_0$ norm，zero-order norm）**（`TFW7.pdf` p. 234、`TFW_Write4.pdf` p. 234）：

$$
\left\|x\left[n\right]\right\|_0 \equiv \lim_{\alpha \to 0} \left(\left\|x\left[n\right]\right\|_\alpha\right)^\alpha = \lim_{\alpha \to 0} \sum_{n=0}^{N-1} \left|x\left[n\right]\right|^\alpha = \sum_{n=0}^{N-1} \left|x\left[n\right]\right|^0 = K
$$

> ⚠️ 待確認：[▶ 22:49](https://youtu.be/YcAe0qUfToQ?t=1369)–[▶ 23:49](https://youtu.be/YcAe0qUfToQ?t=1429) 與 [▶ 25:48](https://youtu.be/YcAe0qUfToQ?t=1548)–[▶ 26:48](https://youtu.be/YcAe0qUfToQ?t=1608) 兩段約一分鐘區間因現場電腦／投影出現短暫問題（老師於 [▶ 26:48](https://youtu.be/YcAe0qUfToQ?t=1608) 提及「電腦可能是稍微有一點問題啦」），音訊近乎靜音而觸發 whisper 幻覺字幕（「法定人數不足／響鐘／感謝觀看」）；公式主體已由老師隨後重述與 `TFW7.pdf` p. 234、`TFW_Write4.pdf` p. 234 完整確認，但不確定兩段停頓間是否有極簡短的口頭備註被漏錄。

依 `TFW_Write4.pdf` p. 234 紅字筆跡與老師在 [▶ 27:18](https://youtu.be/YcAe0qUfToQ?t=1638) 的說明，指數 $0$ 的規則為：

$$
\left|x\left[n\right]\right|^0 = \begin{cases}
1, & \text{if } x\left[n\right] \neq 0, \\
0, & \text{if } x\left[n\right] = 0 \quad \left(\text{約定 } 0^0 = 0\right).
\end{cases}
$$

（註：之所以定義為 $\lim_{\alpha \to 0}\left(\left\|x\right\|_\alpha\right)^\alpha$ 而不是直接取 $\lim_{\alpha\to 0}\left\|x\right\|_\alpha$，是因為外層的 $\alpha$ 次方剛好消去 $1/\alpha$ 次方根，否則當非零個數 $K \ge 2$ 時 $K^{1/\alpha}$ 會發散至 $\infty$。）

- **物理意義**：$L_0$ 範數的值 $K$ 就是向量（或展開係數）中**非零元素的個數（number of nonzero points）**。
- **課堂數值例子**（[▶ 27:49](https://youtu.be/YcAe0qUfToQ?t=1669)）：若在 $1{,}000{,}000$ 個係數當中，只有 $3$ 個不為 $0$（例如 1.4 節範例中的 $3,\; 2.5,\; 2.5$），其餘全為 $0$，那麼不論這三個非零係數的數值多大，其 $L_0$ 範數一律等於 $3$。相反地，若改算 $L_1$ 或 $L_2$ 範數，則 $3,\; 2.5,\; 2.5$ 的實際數值大小就會直接影響範數結果。

[▶ 28:51](https://youtu.be/YcAe0qUfToQ?t=1731)–[▶ 29:55](https://youtu.be/YcAe0qUfToQ?t=1795) **壓縮感知名稱的由來與物理動機**：

> 【口頭】Matching Pursuit 考慮的正是 $L_0$ 範數最佳化問題——希望能用**最少個數**的基底來逼近原訊號。回到 1.4 節的範例，原本在資料壓縮上必須記錄 $31$ 個傅立葉係數，改用三參數原子後只需要記錄 $3$ 個係數，壓縮效果大幅提升。這也是為什麼這一系列以最小化 $L_0$ 範數為出發點的訊號處理理論被稱為**壓縮感知（Compressive Sensing）**：雖然近年來很多人將它應用於機器學習與訊號分析，它最原始的目的就是**資料壓縮**——用更精簡的資料量來逼近訊號。

> ⚠️ 逐字稿缺字：[▶ 28:51](https://youtu.be/YcAe0qUfToQ?t=1731) 原字幕「原本我們在壓縮上面，我們要記錄 31 個投幣，但現在我們就只需要記錄 30 個投幣」，依上下文與 1.4 節範例（31 項 vs. 3 項）應修正為「記錄 **31 個係數**……只需要記錄 **3 個係數**」。

### 4.3 為何 $L_2$ 最容易最佳化，而 $L_0$ 極難最佳化？

[▶ 29:55](https://youtu.be/YcAe0qUfToQ?t=1795) 老師從微積分與最佳化的角度比較不同範數的求解難度：

- **$L_2$ 範數最容易最佳化**：$L_2$ 範數的平方是二次函數，對係數做偏微分（partial derivative）後就變成**一次的線性方程式（linear equations）**，計算上最簡單、有封閉解（closed-form solution）。
- **$L_0$ 範數極難最佳化**：$L_0$ 範數不連續且高度非凸（`TFW_Write4.pdf` p. 234 紅筆以 W 形折線示意存在大量局部極小值），無法透過微分直接求解。因此若要最小化 $L_0$ 範數（或在固定 $L_0$ 範數下最小化逼近誤差），才必須退而求其次，採用像 Matching Pursuit 這樣的貪婪演算法來逼近。

---

## 5. 方法二：基底追蹤（Basis Pursuit）與 $L_1$ 範數鬆弛

[▶ 30:57](https://youtu.be/YcAe0qUfToQ?t=1857)

由於 $L_0$ 範數的最佳化過於困難，學者進一步提出**基底追蹤（Basis Pursuit, BP）**（`TFW7.pdf` pp. 233–234）：將原本問題中的 $L_0$ 範數替換（鬆弛）為**一階範數（$L_1$ norm）**。

### 5.1 $L_1$ 範數的定義與凸性

[▶ 30:57](https://youtu.be/YcAe0qUfToQ?t=1857)–[▶ 31:29](https://youtu.be/YcAe0qUfToQ?t=1889) 在 $L_\alpha$ 範數的通式中代入 $\alpha = 1$（每個係數都取絕對值的一次方後相加），即得 **$L_1$ 範數（first-order norm）**：

$$
\left\|c\right\|_1 = \sum_{m} \left|c_m\right| = \left|c_0\right| + \left|c_1\right| + \left|c_2\right| + \cdots \qquad \left(\text{離散向量：}\left\|x\left[n\right]\right\|_1 = \sum_{n=0}^{N-1} \left|x\left[n\right]\right|\right)
$$

> ⚠️ 逐字稿缺字：[▶ 30:57](https://youtu.be/YcAe0qUfToQ?t=1857) 原字幕在說明 $L_1$ 範數時出現「把我們這邊全部都變成是 1，那個 $\alpha$ 全部都變成 0 次方」，應為「$\alpha$ 全部都變成 **1 次方**」（前後句明確強調是一次方且每個係數加上絕對值相加）。

- **物理意義**：所有係數（振幅）的絕對值總和（sum of amplitudes）。
- **最佳化難度的折衷**：雖然 $L_1$ 範數在最佳化上仍不如 $L_2$ 範數（二次函數）那麼容易，但與極難求解的 $L_0$ 範數相比，難度已大幅降低。

> 【講義補充】`TFW7.pdf` p. 234 紅字點出關鍵數學性質：**當 $\alpha \ge 1$ 時，$L_\alpha$ 範數為凸函數（convex）**（`TFW_Write4.pdf` p. 234 紅筆於此處畫出 U 形凸函數與 W 形非凸函數對比：凸最佳化問題的局部極小值即為全域極小值，不會陷入局部陷阱）。$L_1$ 範數正是所有凸範數中階數最低、最接近 $L_0$ 稀疏性特質的選擇。

### 5.2 Basis Pursuit 的三個 $L_1$ 最佳化問題

[▶ 31:59](https://youtu.be/YcAe0qUfToQ?t=1919)–[▶ 33:03](https://youtu.be/YcAe0qUfToQ?t=1983) 改採 $L_1$ 範數後，我們不再死守「只用極少數（例如 3 個）基底」的硬限制，而是允許稍微多用幾個基底，只要讓係數的絕對值總和 $\left\|c\right\|_1$ 最小即可。對應原本的三個問題（`TFW7.pdf` p. 233）：

- **Problem 1**：最小化 $\left\|c\right\|_1$，使得
  $$
  x\left(t\right) = \sum_{m} c_m b_m\left(t\right)
  $$
- **Problem 2**（`TFW_Write4.pdf` p. 233 紅線標註）：最小化 $\left\|c\right\|_1$，使得
  $$
  \int \left|x\left(t\right) - \sum_{m} c_m b_m\left(t\right)\right|^2 dt < \text{threshold}
  $$
- **Problem 3**：在 $\left\|c\right\|_1 \le M$ 的限制下，最小化逼近誤差
  $$
  \int \left|x\left(t\right) - \sum_{m} c_m b_m\left(t\right)\right|^2 dt
  $$

總結比較：無論是 **Matching Pursuit**（貪婪法逐一做內積近似 $L_0$ 問題）還是 **Basis Pursuit**（改解凸的 $L_1$ 最佳化問題），目標都是用更一般化、數量龐大的多參數基底取代傳統傅立葉基底，從中篩選出最貼近原始訊號的稀疏表示。

### 5.3 壓縮感知參考文獻導覽

[▶ 33:35](https://youtu.be/YcAe0qUfToQ?t=2015) 【口頭】老師鼓勵對壓縮感知（Compressive Sensing）有興趣的同學研讀講義最後兩頁（`TFW7.pdf` pp. 235–236）所列出的經典文獻，並表示雖然其中的數學推導較多，但以臺大學生的數學基礎慢慢研讀都足以理解。

> 【講義補充】`TFW7.pdf` pp. 235–236 列出之核心參考文獻包括：Mallat & Zhang（1993，最早提出 Matching Pursuit）、Chen, Donoho & Saunders（1998，最早提出 Basis Pursuit）、Donoho（2006，最早提出 Compressed Sensing 概念）、Candès & Wakin（2008，Compressive Sampling 教學導論）、Foucart & Rauhut（2013，壓縮感知數學專書），以及針對分散式／正交匹配追蹤／無損音訊壓縮的延伸應用論文。

---

## 6. 第七章總結與預告：時頻平面上的運動

[▶ 33:35](https://youtu.be/YcAe0qUfToQ?t=2015)–[▶ 34:05](https://youtu.be/YcAe0qUfToQ?t=2045)

至此，課程對「**時頻分析大家族**」（STFT、Gabor Transform、Wigner Distribution Function、Cohen's Class、S Transform、Generalized Spectrogram、Reassignment / Synchrosqueezing、Time-Variant Basis Expansion / Compressive Sensing）的各主要成員皆已介紹完畢。

下一個單元（第八章，對應 `TFW8.pdf` p. 237 起）將開始討論**時頻平面上的運動（Motions on the Time-Frequency Distribution）**，影片於此切至下一節課。

> 【講義補充】`TFW8.pdf` p. 237 指出一維傅立葉頻譜只有調變（modulation）與縮放（scaling）兩種變形，而二維時頻平面上則有七種運動與變形：水平平移、垂直平移、縮放、錯切、廣義錯切、旋轉與扭轉，將於下一集正式展開。

---

## 7. 一頁速查表

### 多參數基底（Atoms）比較

| 基底類型 | 數學式（`TFW7.pdf` pp. 221–223） | 參數與物理意義 | 時頻圖形狀（p. 224） |
|---|---|---|---|
| Fourier Series 基底 | $\varphi_m\left(t\right) = \exp\!\left(j2\pi f_m t\right)$ | $f_m$：固定頻率；振幅恆為 $1$ | 貫穿全時間軸的水平亮帶 |
| 三參數原子（1993） | $\varphi_{t_0, f_0, \sigma}\left(t\right) = \dfrac{2^{1/4}}{\sigma^{1/2}} e^{j2\pi f_0 t} e^{-\pi\left(t-t_0\right)^2/\sigma^2}$ | $t_0$：中心時間；$f_0$：頻率；$\sigma$：寬度縮放 | 集中於 $t_0$ 的水平橢圓亮斑 |
| 四參數原子／Chirplet（1999） | $\varphi_{t_0, f_0, \sigma, \eta}\left(t\right) = \dfrac{2^{1/4}}{\sigma^{1/2}} e^{j2\pi\left(f_0 t + \frac{\eta}{2}t^2\right)} e^{-\pi\left(t-t_0\right)^2/\sigma^2}$ | 增加 $\eta$：chirp rate，使 $f_{\text{inst}}\left(t\right) = f_0 + \eta t$ | 集中於 $t_0$、斜率為 $\eta$ 的傾斜橢圓 |

### 過完備多參數原子的三大瓶頸

1. **字典規模爆炸**：多參數取笛卡兒積（例：$1000 \times 100 \times 10 = 10^6$，四參數達 $10^7$）。
2. **非正交性**：取 $t_0 = f_0 = 0$、不同寬度 $\sigma_1 \neq \sigma_2$，兩處處為正的高斯函數內積必 $> 0$，無法獨立算係數。
3. **無快速演算法**：無法使用類似 FFT 的蝶形架構，實務計算極耗時。

### 廣義範數與兩種追蹤方法速查（`TFW7.pdf` pp. 231–234）

| 概念／方法 | 核心公式／流程 | 物理意義與推導關鍵一步 |
|---|---|---|
| 廣義 $L_\alpha$ 範數 | $\left\|x\right\|_\alpha = \left(\sum_{n=0}^{N-1}\left|x\left[n\right]\right|^\alpha\right)^{1/\alpha}$ | $\alpha \ge 1$ 時為凸函數（無非全域局部極小值） |
| $L_2$ 範數 | $\left\|x\right\|_2 = \sqrt{\sum_{n=0}^{N-1}\left|x\left[n\right]\right|^2}$ | 歐氏距離；平方微分變線性方程式，最易最佳化 |
| $L_0$ 範數 | $\left\|x\right\|_0 = \lim_{\alpha\to 0}\left(\left\|x\right\|_\alpha\right)^\alpha = \sum \left|x\left[n\right]\right|^0$ | 非零元素個數（稀疏度）；不連續且非凸，極難直接最佳化 |
| $L_1$ 範數 | $\left\|x\right\|_1 = \sum_{n=0}^{N-1}\left|x\left[n\right]\right|$ | 振幅絕對值總和；最接近 $L_0$ 的凸範數鬆弛 |
| **Matching Pursuit（貪婪法）** | 重複選 $m = \arg\max_m \left|\left\langle x_r, b_m\right\rangle\right|$，$\mu_n = \left\langle x_r, b_m\right\rangle$，$x_r \leftarrow x_r - \mu_n b_m$ | 近似解 $L_0$ 問題；單步使 $\left\|x_r - \mu b_m\right\|_2^2 = \left\|x_r\right\|_2^2 - \left|\left\langle x_r, b_m\right\rangle\right|^2$ 下降最多，但非全域最佳且內積次數極大 |
| **Basis Pursuit** | 將目標／限制中的 $\left\|c\right\|_0$ 替換為 $\left\|c\right\|_1$ | 轉為凸最佳化問題，求解難度遠低於 $L_0$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 時頻平面上的傾斜橢圓（Chirplet，二次相位 $\frac{\eta}{2}t^2$） | Ch. VIII（`TFW8.pdf`）時頻平面上的錯切（Shearing）與旋轉（Rotation，分數傅立葉轉換 FRFT） |
| 過完備基底與稀疏展開（資料壓縮動機） | Ch. X（`TFW10.pdf`）時頻分析於資料壓縮之應用，以及 Ch. XII–XV（`TFW12–15.pdf`）小波轉換（正交且具快速演算法的多尺度基底展開） |
| 時頻分析大家族總結 | Ch. VIII–X（`TFW8–10.pdf`）進入時頻幾何變換與濾波器設計等進階應用 |

---

## 附：本集一句話總結

> **過完備多參數原子（三參數原子與 Chirplet）能以極少項數精準逼近時變訊號，卻因字典龐大、非正交且缺乏快速演算法而面臨計算瓶頸；壓縮感知將其化為 $L_0$ 稀疏最佳化問題，分別催生出逐次取最大內積的貪婪「匹配追蹤（Matching Pursuit）」，以及鬆弛為凸的 $L_1$ 範數的「基底追蹤（Basis Pursuit）」。**

---

## ⚠️ 待確認清單

1. [▶ 22:49](https://youtu.be/YcAe0qUfToQ?t=1369)–[▶ 23:49](https://youtu.be/YcAe0qUfToQ?t=1429) 與 [▶ 25:48](https://youtu.be/YcAe0qUfToQ?t=1548)–[▶ 26:48](https://youtu.be/YcAe0qUfToQ?t=1608) 兩段約一分鐘區間因現場電腦出現短暫異常，音訊近乎靜音而觸發 whisper 幻覺字幕（「法定人數不足／響鐘／感謝觀看」）；數學定義已由老師後續口頭講解與 `TFW7.pdf` p. 234、`TFW_Write4.pdf` p. 234 核對完整，惟無法確認該兩段停頓期間是否有極簡短口頭備註漏錄。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/1-1 錄影逐字稿（whisper large-v3-turbo，34:19）與講義 `TFW7.pdf`、`TFW_Write4.pdf`、`TFW8.pdf` 整理。*
